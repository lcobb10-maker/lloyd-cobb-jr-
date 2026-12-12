"""Dependency-free public benchmark artwork. No network or private data access."""
from pathlib import Path
from datetime import date
from html import escape
import json, math

def artwork(day, root):
    day=date.fromisoformat(str(day))
    root=Path(root)
    data=root/"benchmarks"/f"{day}.json"
    rows=[]
    if data.exists():
        obj=json.loads(data.read_text())
        if obj.get("date")!=str(day) or obj.get("scope")!="public-fixture": raise ValueError("invalid public benchmark")
        for row in obj["workers"]:
            n,v=row["slots"],row["tasks_per_second"]
            if type(n)!=int or not 1<=n<=128 or type(v) not in (int,float) or not math.isfinite(v) or not 0<v<=1000000: raise ValueError("invalid metric")
            rows.append((n,v))
        if not 1<=len(rows)<=8 or len({n for n,v in rows})!=len(rows): raise ValueError("invalid series")
        rows.sort()
    peak=max((v for n,v in rows),default=1)
    ascii_lines=["Ittoldem | Chunwu News | "+str(day),"  O    /!\\    O"," /|\\  [QUEUE] /|\\"," / \\  [_____] / \\",""]
    for n,v in rows: ascii_lines.append(f"{n:3} workers | "+"#"*max(1,round(28*v/peak))+f" {v:.2f} tasks/s")
    if not rows: ascii_lines.append("NO NEW PUBLIC BENCHMARK TODAY")
    ascii_lines.append("Fictional office scene; fixture measurements only.")
    svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 440" role="img" aria-label="Ittoldem office satire and benchmark chart">','<defs><pattern id="hatch" width="6" height="6" patternUnits="userSpaceOnUse"><path d="M0 6L6 0" stroke="#26221d" stroke-width=".6"/></pattern></defs>','<rect width="800" height="440" fill="#f3ead5"/><g fill="#201c17" font-family="Georgia,serif">','<text x="400" y="40" text-anchor="middle" font-size="34" font-weight="bold">Ittoldem</text>',f'<text x="400" y="62" text-anchor="middle" font-size="15">{day} • Chunwu News</text>','<path d="M20 75H780" stroke="#201c17" stroke-width="3"/>']
    for i,caption in enumerate(("AGENT SWARM","WORKER POOL","WATCHMAN")):
        x=25+i*255
        svg.append(f'<g transform="translate({x} 85)"><rect width="240" height="155" fill="none" stroke="#201c17" stroke-width="2"/><text x="120" y="20" text-anchor="middle" font-size="14">{caption}</text><g stroke="#201c17" stroke-width="2"><circle cx="55" cy="55" r="17" fill="#f3ead5"/><path d="M38 52Q55 30 72 52M48 57h2m10 0h2M49 65q6 -5 12 0M55 72v40m-22 -20 22 -12 23 12m-23 20 -15 22m15 -22 15 22" fill="none"/><rect x="95" y="105" width="125" height="18" fill="url(#hatch)"/>')
        for j in range((6,3,1)[i]): svg.append(f'<rect x="{110+j%2*35}" y="{91-j*9}" width="52" height="8" fill="#f3ead5"/>')
        svg.append('</g></g>')
    if rows:
        for i,(n,v) in enumerate(rows):
            y=258+i*min(18,144/len(rows))
            svg.append(f'<text x="30" y="{y+11}" font-size="12">{n} workers</text><rect x="130" y="{y}" width="{500*v/peak:.2f}" height="12" fill="url(#hatch)" stroke="#201c17"/><text x="640" y="{y+11}" font-size="12">{v:.2f} tasks/s</text>')
    else: svg.append('<text x="400" y="300" text-anchor="middle" font-size="19">NO NEW PUBLIC BENCHMARK TODAY</text>')
    svg.append('<text x="400" y="425" text-anchor="middle" font-size="12">Fictional scene • Public fixture data only • Not production qualification</text></g></svg>')
    return "\n".join(ascii_lines), "".join(svg)

def publish(day,root,article=''):
    root=Path(root); ascii_art,svg=artwork(day,root)
    from block_headers import banner
    title=next((line.strip('* ') for line in article.splitlines() if line.startswith('*Chunwu News')),str(day))
    ascii_art=banner(title,article)+'\n'+ascii_art
    for suffix,body in (("svg",svg),("ascii.txt",ascii_art+"\n")):
        p=root/f"{day}.{suffix}"
        try:
            with p.open("x",encoding="utf-8") as f:f.write(body)
        except FileExistsError: pass
    return ascii_art
