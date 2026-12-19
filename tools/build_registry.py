import json,re
from pathlib import Path
IGNORE={"restaurant"}
KNOWN={"abhiruchi":"abhiruchi","freshcut":"1234"}
rx=re.compile(r"Demo\s+(?:PIN|password|pass|login)\s*[:=]?\s*([^\s<'\"]+)",re.I)
out=[]
for d in sorted(Path("demos").iterdir()):
    if not d.is_dir() or d.name in IGNORE or not (d/"index.html").exists(): continue
    t=(d/"index.html").read_text(encoding="utf-8",errors="ignore")
    m=re.search(r"<title>(.*?)</title>",t,re.S)
    name=re.split(r"\s[|\u2013\u2014-]\s",m.group(1).strip())[0].strip() if m else d.name
    adm=d/"admin.html"; pin=""
    if adm.exists():
        m=rx.search(adm.read_text(encoding="utf-8",errors="ignore"))
        pin=m.group(1) if m else KNOWN.get(d.name,"")
    out.append({"folder":d.name,"name":name or d.name,"site":"demos/%s/"%d.name,"admin":("demos/%s/admin.html"%d.name) if adm.exists() else "","pin":pin})
Path("demos/registry.js").write_text("window.DEMOS="+json.dumps(out,indent=1,ensure_ascii=False)+";\n",encoding="utf-8")
print("registry:",len(out),"demos,",sum(1 for o in out if o["admin"]),"with admin")
