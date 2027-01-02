"""Complete the G22 manifest after the frozen comparator wrote its tables."""
import csv,json,hashlib
from datetime import datetime
from pathlib import Path
p=Path(__file__).resolve().parent
b=(p/"PREREGISTRATION_LOCK.json").read_bytes()
lock=json.loads(b)
assert hashlib.sha256((p/"compare_evidence.py").read_bytes()).hexdigest()==lock["code_sha256"]
with (p/"G22_NATURAL_GEOMETRY_COMPARISONS.csv").open() as f: rows=list(csv.DictReader(f))
with (p/"G22_OBJECT_AND_TERRAIN_REMOVALS.csv").open() as f: ablations=list(csv.DictReader(f))
with (p/"G22_TEXT_ELIGIBILITY.csv").open() as f: texts=list(csv.DictReader(f))
assert len(rows)==9 and len(ablations)==27 and len(texts)==4
sim=[r for r in rows if r["reference"]=="NATURAL_ONLY" and r["arm"]=="TWO_GROUP_SIMULTANEOUS"]
out=dict(run_id=p.parent.name,stage=22,decision="NATURAL_GEOMETRY_REUSE_PASS_TEXT_NOT_TESTED_INPUT_ELIGIBILITY",
         prereg_lock_sha256=hashlib.sha256(b).hexdigest(),end=datetime.now().astimezone().isoformat(),
         natural_to_simultaneous_gain=sum(float(r["raw_mse_delta"])<0 and float(r["scaled_mse_delta"])<0 for r in sim),
         new_training_updates=0,new_inference_calls=0,formal_adoption="HOLD",
         recovery="Frozen comparator wrote all CSVs; a local variable collision interrupted manifest naming; manifest finalized without rerunning comparisons.")
with (p/"G22_RUN_MANIFEST.json").open("x") as f: json.dump(out,f,indent=2);f.write("\n")
