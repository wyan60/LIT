"""Verify embedded figures and create a new manifest ZIP from source-safe outputs."""
from pathlib import Path
import base64,hashlib,json,re,sys,zipfile
from html.parser import HTMLParser
d=Path(sys.argv[1]).resolve()
k=d.parent.name[:3]
def hashes(b):
    return {"size":len(b),"sha256":hashlib.sha256(b).hexdigest(),
            "blob":hashlib.sha1(f"blob {len(b)}\0".encode()+b).hexdigest()}
class Images(HTMLParser):
    def __init__(self):super().__init__();self.count=0
    def handle_starttag(self,tag,attrs):
        if tag!="img":return
        a=dict(attrs)
        assert a["src"].startswith("data:image/png;base64,")
        val=hashes(base64.b64decode(a["src"].split(",",1)[1],validate=True))["sha256"]
        assert val==a["data-source-sha256"] and val in known
        self.count+=1
files={p.name:hashes(p.read_bytes()) for p in sorted(d.iterdir()) if p.is_file()}
assert all(Path(n).suffix in {".py",".js",".json",".csv",".md",".html",".svg",".png",".pdf"} for n in files)
assert not any(p.is_symlink() for p in d.iterdir())
known={r["sha256"] for r in files.values()}
parser=Images();parser.feed((d/f"{k}_REPORT_JA.html").read_text());assert parser.count==1
manifest=d/"PACKAGE_MANIFEST.json"
with manifest.open("x") as f:json.dump({"run_id":d.parent.name,"version":"1.0","access":"SOURCE_SAFE","members":files},f,indent=2);f.write("\n")
files[manifest.name]=hashes(manifest.read_bytes())
s=d/"SHA256SUMS"
with s.open("x") as f:f.write("".join(f"{r['sha256']}  {n}\n" for n,r in files.items()))
files[s.name]=hashes(s.read_bytes())
z=d.parent/f"LIT-P5-{k}-001_v1.0_20270102_PUBLIC.zip"
with zipfile.ZipFile(z,"x",compression=zipfile.ZIP_DEFLATED) as f:
    for n in files:f.write(d/n,n)
with zipfile.ZipFile(z) as f:
    assert f.testzip() is None and set(f.namelist())==set(files)
    assert all(hashes(f.read(n))==v for n,v in files.items())
print(json.dumps({"id":d.parent.name,"files":files,"zip":{"name":z.name,**hashes(z.read_bytes())}}))
