import csv,re,hashlib,json
from pathlib import Path
D=Path(__file__).resolve().parent
src=D/'private/register_sources'
cols={'SCRIPT_REGISTER.csv':'scripts','RUN_REGISTER.csv':'runs','WORKFLOW_REGISTER.csv':'workflows','COMPUTATIONAL_ASSET_REGISTER.csv':'computations','OPEN_ISSUES.csv':'issue_records'}
stages=['A0'+str(i) for i in range(1,9)]+['DM01-CHECKPOINT']
rows={s:dict(stage=s,**dict.fromkeys(cols.values(),0)) for s in stages}
manifest={}
for filename,col in cols.items():
 p=src/filename; b=p.read_bytes()
 manifest[filename]={'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
 with p.open(encoding='utf-8-sig') as f:
  for r in csv.DictReader(f):
   key=next(iter(r.values()))
   if not key:continue
   m=re.match(r'^ES-M02-(A0[1-8]|DM01-CHECKPOINT)(?:-|$)',key)
   if m:rows[m.group(1)][col]+=1
out=list(rows.values())
out += [dict(stage='A01-A08_TOTAL',**{c:sum(rows[s][c] for s in stages[:8]) for c in cols.values()})]
assert [out[-1][x] for x in ['scripts','runs','workflows','computations']]==[182,149,29,56]
with (D/'public/STAGE_REGISTER_COUNTS.csv').open('w',encoding='utf8',newline='') as f:
 w=csv.DictWriter(f,fieldnames=list(out[0]),lineterminator='\n');w.writeheader();w.writerows(out)
(D/'public/REGISTER_SOURCE_MANIFEST.json').write_text(json.dumps({'base_commit':'9821afb65150e60a8184344e0509d923d2f0dbb6','registers':manifest,'scope':'prefix ES-M02-A01 through A08; prior checkpoint separate, issue records not open count'},indent=2)+'\n')
print(out[-1])
