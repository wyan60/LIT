"""Compile both standalone HTML files; public export is always projected first."""
from pathlib import Path
import base64,hashlib,json,os
from public_summary_adapter import validate_public

os.umask(0o077)
safe=Path(__file__).resolve().parent
private=safe.parent/"restricted"
template=(safe/"viewer_template.html").read_text()
js=(safe/"integration_bridge.js").read_text()+"\n"+(safe/"viewer.js").read_text()
def render(data,p):
    h=base64.b64encode(hashlib.sha256(js.encode()).digest()).decode()
    payload=json.dumps(data,ensure_ascii=False,separators=(",",":")).replace("<","\\u003c")
    result=template
    for k,v in (("SCRIPT_HASH",h),("CSS",(safe/"viewer.css").read_text()),("DATA",payload),("SCRIPT",js)):
        assert result.count("@@"+k+"@@")==1
        result=result.replace("@@"+k+"@@",v)
    with p.open("x") as f:f.write(result)
public=validate_public(json.loads((safe/"G27E_PUBLIC_DATA.json").read_text()))
render(public,safe/"G27E_VIEWER_PUBLIC.html")
if (private/"G27E_PRIVATE_DATA.json").is_file():
    assert private.stat().st_mode&0o077==0
    render(json.loads((private/"G27E_PRIVATE_DATA.json").read_text()),private/"G27E_VIEWER_PRIVATE.html")
