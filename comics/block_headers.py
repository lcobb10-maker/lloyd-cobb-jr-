"""High-contrast terminal mastheads; standard library only."""
import re, unicodedata
PATTERNS={"queue":("▣","████ ▓▓▓▓ ████"),"sqlite":("🧱","████████ ░ ████"),"swarm":("⚡","██ ██ ██ ██ ██"),"worker":("⚙","████ ▓▓ ████"),"watchman":("🔍","████ ░░ ████"),"renderer":("🎨","▓▓ ████ ▓▓"),"memory":("◆","████ ▣▣ ████")}
PATTERNS.update({'retinol':('◆','████ ░░ ████'),'retinoid':('◆','████ ░░ ████'),'sunscreen':('☀','████████ ▓▓'),'pilling':('▣','▓▓ ░░ ▓▓'),'niacinamide':('◆','██ ▓▓ ██'),'beauty':('✦','████ ▣ ████')})
def width(s):
    return sum(0 if unicodedata.combining(c) or unicodedata.category(c) in ("Cf","Mn","Me") else 2 if unicodedata.east_asian_width(c) in ("W","F") else 1 for c in s)
def banner(title, article):
    words=set(re.findall(r"[a-z]+",article.lower()))
    hits=[(key,*value) for key,value in PATTERNS.items() if key in words or key+"s" in words]
    if not hits:hits=[("systems","◆","████ ▓▓ ████")]
    lines=["Ittoldem | Chunwu News",title]+[f"{icon} {key.upper()}  {pattern}" for key,icon,pattern in hits]
    n=max(36,max(map(width,lines))+4)
    return "\n".join(["█"*n]+["█ "+line+" "*(n-3-width(line))+"█" for line in lines]+["█"*n])
