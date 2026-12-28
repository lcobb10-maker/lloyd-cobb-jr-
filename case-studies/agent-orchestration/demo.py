"""Reproducible orchestration example: seven local workers, synthetic event intake.
Workers propose; a separate coordinator validates and records. No model, API or payment calls.
Run: python3 demo.py
"""
import concurrent.futures as cf
import hashlib, json, os, sqlite3, subprocess, sys, tempfile
from pathlib import Path

def enc(x):
    return json.dumps(x, sort_keys=True, separators=(",", ":"), ensure_ascii=False)
def digest(x):
    return hashlib.sha256(enc(x).encode()).hexdigest()

TASKS = {
    "intake": ("summarize", ()),
    "privacy": ("check_consent", ()),
    "availability": ("check_capacity", ()),
    "routing": ("route_request", ("intake", "privacy")),
    "review": ("review_request", ("routing", "availability")),
    "audit": ("verify_evidence", ("review",)),
    "export": ("draft_confirmation", ("audit",)),
}
FIXTURE = {"request": "E-001", "guests": 16, "capacity": 20, "consent": True, "purpose": "meeting"}

def worker(role, request):
    action, deps = TASKS[role]
    data = request["data"]
    if role == "intake": value = {"request": data["request"], "purpose": data["purpose"]}
    elif role == "privacy": value = {"consented": data["consent"] is True}
    elif role == "availability": value = {"fits": data["guests"] <= data["capacity"]}
    elif role == "routing": value = {"queue": "event_review" if request["deps"]["privacy"]["consented"] else "hold"}
    elif role == "review": value = {"review_ready": request["deps"]["routing"]["queue"] == "event_review" and request["deps"]["availability"]["fits"]}
    elif role == "audit": value = {"verified_review": request["deps"]["review"]["review_ready"]}
    else: value = {"status": "draft_ready" if request["deps"]["audit"]["verified_review"] else "hold", "sent": False}
    return {"role": role, "action": action, "input_sha256": digest(request), "result": value}

def valid_graph(tasks):
    remaining = set(tasks)
    done = set()
    while remaining:
        ready = {r for r in remaining if set(tasks[r][1]) <= done}
        if not ready: return False
        remaining -= ready
        done |= ready
    return True

def request_for(role, completed, data):
    deps = TASKS[role][1]
    if not set(deps) <= set(completed): raise ValueError("unresolved dependency")
    return {"data": data, "deps": {k: completed[k] for k in deps}}

def validate(role, request, response, completed):
    if role in completed: raise ValueError("duplicate")
    if set(response) != {"role","action","input_sha256","result"}: raise ValueError("unexpected schema")
    if response["role"] != role or response["action"] != TASKS[role][0]: raise ValueError("unauthorized role/action")
    if response["input_sha256"] != digest(request): raise ValueError("modified input")
    if response["result"] != worker(role, request)["result"]: raise ValueError("result disagrees with deterministic fixture validator")
    if not set(TASKS[role][1]) <= set(completed): raise ValueError("unresolved dependency")

def run_child(role, request):
    p = subprocess.Popen([sys.executable, __file__, "--worker", role],stdin=subprocess.PIPE,stdout=subprocess.PIPE,stderr=subprocess.PIPE,text=True)
    out, err = p.communicate(enc(request), timeout=5)
    if p.returncode: raise RuntimeError(err)
    return p.pid, json.loads(out)

def run(data, dbpath):
    assert valid_graph(TASKS)
    db = sqlite3.connect(dbpath)
    db.execute("CREATE TABLE events (seq INTEGER PRIMARY KEY, role TEXT UNIQUE, body TEXT, prev TEXT, digest TEXT)")
    db.execute("CREATE TRIGGER no_update BEFORE UPDATE ON events BEGIN SELECT RAISE(ABORT,'append only'); END")
    db.execute("CREATE TRIGGER no_delete BEFORE DELETE ON events BEGIN SELECT RAISE(ABORT,'append only'); END")
    completed, pids, trace = {}, set(), []
    head = "0"*64
    with cf.ThreadPoolExecutor(max_workers=3) as pool:
        while len(completed) < len(TASKS):
            ready = [r for r,(_,deps) in TASKS.items() if r not in completed and set(deps) <= set(completed)]
            if not ready: raise RuntimeError("deadlock")
            requests = {r: request_for(r, completed, data) for r in ready}
            futures = {r:pool.submit(run_child,r,requests[r]) for r in ready}
            for role in ready:
                pid, response = futures[role].result(timeout=6)
                pids.add(pid)
                validate(role,requests[role],response,completed)
                body = enc(response)
                event = {"prev":head,"body":body}
                tail = digest(event)
                db.execute("INSERT INTO events VALUES(?,?,?,?,?)",(len(completed)+1, role,body,head,tail))
                db.commit()
                completed[role]=response["result"]
                trace.append({"role":role,"action":response["action"],"result":response["result"],"digest":tail})
                head=tail
    db.close()
    db = sqlite3.connect(dbpath)
    prev="0"*64
    for role, body, p, h in db.execute("SELECT role,body,prev,digest FROM events ORDER BY seq"):
        assert p==prev and h==digest({"prev":prev,"body":body})
        prev=h
    assert prev==head
    for sql in ("UPDATE events SET role='bad' WHERE seq=1","DELETE FROM events WHERE seq=1"):
        try: db.execute(sql)
        except sqlite3.DatabaseError: pass
        else: raise AssertionError("history mutation admitted")
    db.close()
    return {"workers":len(pids),"events":len(trace),"chain_verified":True,"state":completed["export"],"trace":trace}

def negative_checks():
    req=request_for("intake",{},FIXTURE)
    good=worker("intake",req)
    cases=[
        ("cross-role",lambda:validate("intake",req,{**good,"role":"privacy"},{})),
        ("unauthorized action",lambda:validate("intake",req,{**good,"action":"send"},{})),
        ("tampered input",lambda:validate("intake",req,{**good,"input_sha256":"0"*64},{})),
        ("unexpected schema",lambda:validate("intake",req,{**good,"extra":"field"},{})),
        ("duplicate",lambda:validate("intake",req,good,{"intake":good["result"]})),
        ("unresolved dependency",lambda:request_for("review",{},FIXTURE)),
    ]
    for name, fn in cases:
        try: fn()
        except ValueError: pass
        else: raise AssertionError(name)
    assert not valid_graph({"a":("x",("b",)),"b":("y",("a",))})
    return [name for name,_ in cases]+["cycle","receipt update","receipt delete"]

if __name__=="__main__":
    if len(sys.argv)>1 and sys.argv[1]=="--worker":
        print(enc(worker(sys.argv[2],json.load(sys.stdin))))
    else:
        with tempfile.TemporaryDirectory() as d:
            accepted=run(FIXTURE,Path(d)/"ok.sqlite")
            denied=run({**FIXTURE,"consent":False},Path(d)/"no.sqlite")
        assert accepted["workers"]==7 and denied["workers"]==7
        assert accepted["state"]=={"status":"draft_ready","sent":False}
        assert denied["state"]=={"status":"hold","sent":False}
        receipt={"scope":"synthetic local reproduction; distinct scripted processes, no LLM calls","accepted":accepted,"denied":denied,"negative_checks":negative_checks(),"production":False,"external_calls":0}
        print(json.dumps(receipt,indent=2))
