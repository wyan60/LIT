"""Verify finite offline links, content parity, no private payloads and DOM behavior."""
import base64
import hashlib
import json
from html.parser import HTMLParser
from pathlib import Path
import re
import subprocess
from datetime import datetime

p=Path(__file__).resolve().parent
ws=p.parents[3]
g5=ws/"LIT_Phase4/G5_v1_acceptance/LIT-P4-G5-FORMAL_CANDIDATE_v1.0_20270101_PRIVATE"
g4=next((ws/"LIT_Phase4/G4_SinglePort").glob("LIT-P4-G4_SINGLE_PORT*"))
def sha(f):
    with f.open("rb") as h:return hashlib.file_digest(h,"sha256").hexdigest()
protected=[g5/n for n in ("G5_PACKAGE_MANIFEST.json","README_G5_FINAL_JA.md","ROUTE_REGISTER.csv",
                             "single_port.py","UI_OVERLAY/workbench.html")]
protected.append(g4/"TECHNICAL_REPORT_JA.md")
before={str(x.relative_to(ws)):sha(x) for x in protected}
text=(p/"G27_VIEWER.html").read_text()
class Inspect(HTMLParser):
    def __init__(self):
        super().__init__();self.ids=set();self.links=[];self.csp=""
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if a.get("id"):
            assert a["id"] not in self.ids
            self.ids.add(a["id"])
        assert tag not in {"iframe","object","form","embed"} and not any(k.startswith("on") for k in a)
        if tag=="a": self.links.append(a["href"])
        if tag=="meta" and a.get("http-equiv")=="Content-Security-Policy":self.csp=a["content"]
inspect=Inspect();inspect.feed(text)
js=(p/"viewer.js").read_text()
hash=base64.b64encode(hashlib.sha256(js.encode()).digest()).decode()
assert f"sha256-{hash}" in inspect.csp and "connect-src 'none'" in inspect.csp
assert re.findall(r'<script>([\s\S]*?)</script>',text)==[js]
data=json.loads(re.search(r'<script id="research-data" type="application/json">([\s\S]*?)</script>',text)[1])
a=data["adapter"];config=data["integration"]
assert a==json.loads((p/"G26_ADAPTER.json").read_text()) and config==json.loads((p/"INTEGRATION.json").read_text())
assert sha(p/"G26_ADAPTER.json")=="b2a2d396fe6d2ac6b678cbd98dd6f3540d92bf35f262290db10315e84a6b363b"
assert sha(p/"G26_GRAPH.json")=="44731f403911636bbe3dbe334eca0ded72868d711862be0ad8e9bc9217ddcb41"
assert sha(p/"G26_RELATIONS.csv")=="a5eec1b6e1abeeada838e482d4bc8ec2a5751fdc868b43220d1d90535998d554"
assert len(a["clusters"])==15 and sum(c["n_centers"] for c in a["clusters"])==352
assert all(c["semantic_label"] is None and c["status"]=="PROVISIONAL" for c in a["clusters"])
assert a["science"]["landscape_accuracy"]=="NOT_TESTED" and a["science"]["formal_adoption"]=="HOLD"
assert all(e["knowledge_assertion_id"] is None and e["evidence_independence"]!="VERIFIED_INDEPENDENT"
           for e in a["relations"])
assert all(a in text for a in ("76.8–92.0%","−0.161〜1.000","2015","2017","2021","PROVISIONAL","NOT_TESTED","HOLD"))
def check_shape(v):
    if isinstance(v,dict):
        assert not set(v)&{"coordinates","latitude","longitude","embedding","weight_bytes","cell_labels","raw_text"}
        for item in v.values():check_shape(item)
    if isinstance(v,list):
        for item in v:check_shape(item)
check_shape(data)
deferred={"SHA256SUMS","G27_REPORT_JA.html"}
for url in inspect.links:
    if url.startswith("#"):assert url[1:] in inspect.ids
    elif url not in deferred:assert (p/url).is_file() and "/" not in url
assert all(x["url"].startswith("https://github.com/wyan60/LIT/") and (x.get("blob") or x.get("sha256"))
           for x in config["modules"]+config["lineage"])
proc=subprocess.run(["node",str(p/"test_viewer.js"),str(p/"G27_VIEWER.html")],capture_output=True,text=True,check=True)
for name,fp in before.items():assert sha(ws/name)==fp
out=dict(run_id=p.parent.name,verified_at=datetime.now().astimezone().isoformat(),state="FREEZE_PASS",
         G26_commit=config["g26_commit"],viewer_sha256=sha(p/"G27_VIEWER.html"),
         gui="GUI_NOT_VERIFIED",machine_DOM=proc.stdout.strip(),
         tests=["Inline CSP hash","JSON/CSV/graph SHA parity","no prompt or upload controls","file/fragment links and source catalog",
                "5 windows / 352 centers / 15 IDs","epoch labels and science gates","no restricted fields",
                "withheld concordance/property links","old Phase4/G5 and G4 selected bytes unchanged"],
         selected_frozen_source_sha256=before,new_training=0,new_inference=0,formal_workbench_application="HOLD",
         landscape_accuracy="NOT_TESTED",formal_model_adoption="HOLD",independent_reference="INDEPENDENT_REFERENCE_UNAVAILABLE",
         G25="DEFERRED_TO_LIT_WIDE_CROSS_REGION_MISSION")
with (p/"G27_RUN_MANIFEST.json").open("x") as f:json.dump(out,f,indent=2,ensure_ascii=False);f.write("\n")
print(proc.stdout.strip())
