from pathlib import Path
from datetime import date, datetime, timezone
import argparse

STRIPS = [
("The Queue Under Fire", "SWARM: Four slots! Why is throughput nearly flat?\nPOOL: Two gave 47.87; four gave 49.32. Explain that.", "SQLITE: You suspect my writes, but where is your trace?\nWATCHMAN: Profile the locks before assigning blame in this race.", "Retrospective: December 12 public fixture measured diminishing returns. SQLite contention remains an untested hypothesis. [Public evidence](benchmarks/2026-12-12.json)."),
("The Phantom Lease", "A ghost brought a ticket from years long gone,\nThe clock cried foul as the clerk looked on.", "Check time and ownership before you proceed;\nA signature alone is not all that you need.", "Lease expiration and authoritative ownership are separate checks."),
("The Receipt Parade", "The boss waved hashes and called it a win,\nThe watchman asked what was written within.", "A digest can show if the record was bent;\nIt cannot alone prove the work was well spent.", "Receipt integrity is not independent correctness."),
("The Retry Riot", "The phones rang twice, then a thousand more,\nThe clerk put a queue beside the door.", "Back off with jitter when workers are tight;\nDon't turn a delay into an all-night fight.", "Backpressure is a design principle, not a new benchmark."),
("The Missing Stair", "The foreman ordered the roof installed,\nThe builder stared at the missing wall.", "Check every dependency before you begin;\nA blocked foundation is no place to win.", "Missing prerequisites should fail closed."),
("The Sleeping Worker", "A worker fell asleep with a ticket in hand,\nThe office froze at the foreman's command.", "Fence stale claims and recover with care;\nDon't let two workers own the same chair.", "Crash recovery remains a qualification target."),
("The Swarm Convention", "Three thousand hats filled the meeting hall,\nBut four little desks could not seat them all.", "Keep identities ready and execution small;\nMeasure the throughput before scaling all.", "Registered agents are not simultaneous execution processes."),
]
def render(day):
    offset=(day-date(2026,12,13)).days
    if offset < 0: raise ValueError("Daily series begins 2026-12-13")
    title,a,b,note=STRIPS[offset%len(STRIPS)]
    return f"# Ittoldem\\n".replace("\\n","\n")+f"*Chunwu News | {day} — {title}*\n\n**Panel I — Office disaster**\n\n"+a.replace("\n","  \n")+"\n\n**Panel II — Engineering desk**\n\n"+b.replace("\n","  \n")+f"\n\n**Engineering note:** {note}\n\nFictional editorial strip; no new experimental results claimed. Rotating seven-strip collection.\n"
def main():
    p=argparse.ArgumentParser();p.add_argument("--date",default=datetime.now(timezone.utc).date().isoformat());p.add_argument("--output",type=Path,default=Path("comics"));a=p.parse_args()
    day=date.fromisoformat(a.date); content=render(day) if day>=date(2026,12,13) else '';a.output.mkdir(parents=True,exist_ok=True)
    from artwork import publish
    ascii_art=publish(day,a.output,article=content)
    from artwork import artwork
    import json
    evidence=a.output/'benchmarks'/f'{day}.json'
    lead='No new approved public benchmark is available. This edition is an engineering lesson, not an experimental finding.'
    record='No new measurement; fictional editorial and generalized engineering principle.'
    if evidence.exists():
        rows=json.loads(evidence.read_text())['workers']
        values=', '.join(f"{r['slots']} slots: {r['tasks_per_second']:.2f} tasks/s" for r in rows)
        lead='Public fixture throughput: '+values+'. These are fixture results, not production capacity.'
        record=f'{day}; {values}; public fixture scope; independent production qualification not established. [Dataset](benchmarks/{day}.json).'
    lines=content.splitlines()
    if len(lines)>=2: content='\n'.join(lines[:2])+f'\n\n**The lead.** {lead}\n\n**Fictional strip**\n'+'\n'.join(lines[2:])
    content+=f'\n![Daily comic]({day}.svg)\n\n```text\n{ascii_art}\n```\n\n**Engineering record:** {record}\n'
    target=a.output/f"{day}.md"
    try:
        with target.open("x",encoding="utf-8") as f:f.write(content)
    except FileExistsError: print("Already published:",target)
if __name__=="__main__":main()
