import sys, re
from pathlib import Path
import build_blog as b
ok=True
for f in sys.argv[1:]:
    p=Path(f)
    try:
        m=b.parse_post(p)
    except SystemExit as e:
        print("FAIL",f,e); ok=False; continue
    words=len(re.sub(r"<[^>]+>"," ",m["html"]).split())
    probs=[]
    if m["draft"]: probs.append("draft is true")
    if words<500 or words>1100: probs.append(f"words={words} (want 600-900)")
    if len(m["description"])>160: probs.append("description over 160 chars")
    if not m["sources"]: probs.append("no sources")
    if not m["faq"]: probs.append("no faq")
    if " - " in m["html"] or " -- " in m["html"]: probs.append("spaced hyphen")
    if "UNO take" not in m["html"]: probs.append("no UNO take")
    if "What to do this week" not in m["html"]: probs.append("no What to do this week")
    print(("OK  " if not probs else "WARN"),p.name,words,"; ".join(probs)); ok = ok and not probs
sys.exit(0 if ok else 1)
