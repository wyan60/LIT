"""Compile the offline Viewer with an inline CSP hash and public-safe data."""
from pathlib import Path
import base64
import hashlib
import json
p=Path(__file__).resolve().parent
a=(p/"viewer.js").read_text()
digest=base64.b64encode(hashlib.sha256(a.encode()).digest()).decode()
data={"adapter":json.loads((p/"G26_ADAPTER.json").read_text()),
      "integration":json.loads((p/"INTEGRATION.json").read_text())}
safe=json.dumps(data,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")
t=(p/"viewer_template.html").read_text()
for k,v in (("SCRIPT_SHA",digest),("DATA",safe),("SCRIPT",a)):
    assert t.count("@@"+k+"@@")==1
    t=t.replace("@@"+k+"@@",v)
with (p/"G27_VIEWER.html").open("x") as f:f.write(t)
