"""Original synthetic geometry reuse experiment. Standard library Python 3.10+."""
import hashlib,json,statistics,time,unittest
from pathlib import Path
P=Path(__file__).resolve().parent
VERTICES=((-1,0,-1),(1,0,-1),(1,2,-1),(-1,2,-1),(-1,0,1),(1,0,1),(1,2,1),(-1,2,1))
FACES=((0,1,2),(0,2,3),(5,4,7),(5,7,6),(4,0,3),(4,3,7),(1,5,6),(1,6,2),(3,2,6),(3,6,7),(4,5,1),(4,1,0))
def fixture():
    return [(f"tile-{r:02}-{c:02}",(c*3,0,r*3),("jade","amber","platinum")[(r+c)%3]) for r in range(20) for c in range(20)]
def add(v,t):return tuple(a+b for a,b in zip(v,t))
def encode(x):return json.dumps(x,separators=(",",":"),sort_keys=True).encode()
def digest(x):return hashlib.sha256(encode(x)).hexdigest()
def expanded(rows):
    return {"objects":[{"id":i,"material":m,"vertices":[add(v,t) for v in VERTICES],"faces":FACES} for i,t,m in rows]}
def instanced(rows):
    return {"geometry":{"vertices":VERTICES,"faces":FACES},"instances":[{"id":i,"material":m,"translation":t} for i,t,m in rows]}
def decode_expanded(blob):
    return json.loads(blob)["objects"]
def decode_instanced(blob):
    d=json.loads(blob);g=d["geometry"]
    return [{"id":i["id"],"material":i["material"],"vertices":[add(v,i["translation"]) for v in g["vertices"]],"faces":g["faces"]} for i in d["instances"]]
def bounds(vertices):
    return tuple((min(v[k] for v in vertices),max(v[k] for v in vertices)) for k in range(3))
def intersect_top(b,x,z):
    # A downward vertical ray from y=10 intersects the closed cube bounds.
    return b[0][0]<=x<=b[0][1] and b[2][0]<=z<=b[2][1] and b[1][1]<10
def selection_expanded(data,x,z):
    return [o["id"] for o in data["objects"] if intersect_top(bounds(o["vertices"]),x,z)]
def selection_instanced(data,x,z):
    b=bounds(data["geometry"]["vertices"])
    return [o["id"] for o in data["instances"] if intersect_top(tuple((lo+t,hi+t) for (lo,hi),t in zip(b,o["translation"])),x,z)]
ROWS=fixture()
class TestReuse(unittest.TestCase):
    def test_count(self):self.assertEqual(len(ROWS),400)
    def test_exact_world_geometry(self):self.assertEqual(digest(decode_expanded(encode(expanded(ROWS)))),digest(decode_instanced(encode(instanced(ROWS)))))
    def test_same_ids_materials(self):
        a,b=expanded(ROWS),instanced(ROWS)
        self.assertEqual([(x["id"],x["material"]) for x in a["objects"]],[(x["id"],x["material"]) for x in b["instances"]])
    def test_unique_ids(self):self.assertEqual(len({i for i,t,m in ROWS}),len(ROWS))
    def test_triangle_counts(self):self.assertEqual(sum(len(x["faces"]) for x in expanded(ROWS)["objects"]),len(instanced(ROWS)["geometry"]["faces"])*len(ROWS))
    def test_exact_every_center_ray(self):
        a,b=expanded(ROWS),instanced(ROWS)
        for i,(x,y,z),m in ROWS:
            self.assertEqual(selection_expanded(a,x,z),[i]);self.assertEqual(selection_instanced(b,x,z),[i])
    def test_empty_gaps(self):
        a,b=expanded(ROWS),instanced(ROWS)
        for x,z in [(-4,-4),(1.5,0),(0,1.5),(7.5,12),(60,60),(6,7.5)]:
            self.assertEqual(selection_expanded(a,x,z),[]);self.assertEqual(selection_instanced(b,x,z),[])
    def test_distinct_material_edit(self):
        rows=fixture();rid,t,m=rows[21];rows[21]=(rid,t,"cobalt")
        a,b=expanded(rows),instanced(rows)
        self.assertEqual(digest(decode_expanded(encode(a))),digest(decode_instanced(encode(b))))
        self.assertNotEqual(digest(a["objects"]),digest(expanded(ROWS)["objects"]))
    def test_changed_transform(self):
        rows=fixture();rid,t,m=rows[-1];rows[-1]=(rid,(90,0,90),m)
        a,b=expanded(rows),instanced(rows)
        self.assertEqual(selection_expanded(a,90,90),[rid]);self.assertEqual(selection_instanced(b,90,90),[rid]);self.assertEqual(selection_expanded(a,57,57),[]);self.assertEqual(selection_instanced(b,57,57),[])
    def test_repeat_determinism(self):
        for fn in (expanded,instanced):self.assertEqual(encode(fn(ROWS)),encode(fn(fixture())))
def stats(s):
    return {"runs":len(s),"median_ms":round(statistics.median(s),4),"p95_ms":round(sorted(s)[int(.95*len(s)+.999)-1],4)}
def measure():
    a,b=encode(expanded(ROWS)),encode(instanced(ROWS))
    samples={key:[] for key in ("expanded_encode","instanced_encode","expanded_restore","instanced_restore")}
    calls={"expanded_encode":lambda:encode(expanded(ROWS)),"instanced_encode":lambda:encode(instanced(ROWS)),"expanded_restore":lambda:decode_expanded(a),"instanced_restore":lambda:decode_instanced(b)}
    for f in calls.values():f()
    keys=list(calls)
    for turn in range(40):
        for key in (keys if turn%2==0 else list(reversed(keys))):
            t=time.perf_counter_ns();calls[key]();samples[key].append((time.perf_counter_ns()-t)/1e6)
    return {"scope":"400 original synthetic translated cubes, same IDs, materials and world geometry; CPU JSON encode and world-geometry materialization only, no network, browser, GPU or render benchmark","objects":400,"triangles":4800,"geometry_templates":{"expanded":400,"instanced":1},"representation_bytes":{"expanded":len(a),"instanced":len(b)},"byte_reduction_pct":round(100*(1-len(b)/len(a)),2),"exact_world_sha256":digest(decode_expanded(a)),"independent_route":"run this exact demo.py on another environment","center_ray_expected_ids":400,"gap_ray_expected_misses":6,"measurements":{k:stats(v) for k,v in samples.items()}}
if __name__=="__main__":
    result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(TestReuse))
    if not result.wasSuccessful():raise SystemExit(1)
    report=measure();report["test_methods_passed"]=result.testsRun
    (P/"benchmark.json").write_text(json.dumps(report,indent=2)+"\n")
    print(json.dumps(report,indent=2))
