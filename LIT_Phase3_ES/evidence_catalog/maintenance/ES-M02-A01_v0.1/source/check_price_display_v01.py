#!/usr/bin/env python3
"""Compare manual independently read screen values to source annotation and line field using official pilot world files. Public output aggregate only; manual sample remains private."""
from osgeo import ogr
from pathlib import Path
from collections import defaultdict,Counter
from zipfile import ZipFile
from PIL import Image
import csv,sys,io,json,hashlib
source=Path(sys.argv[1]).resolve(); pilot=Path(sys.argv[2]).resolve(); observations=Path(sys.argv[3]).resolve(); output=Path(sys.argv[4])
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
line_ds=ogr.Open(f'/vsizip/{source}/ROSN_LIN.SHP'); ann_ds=ogr.Open(f'/vsizip/{source}/ROSN_ANN.SHP'); line=line_ds.GetLayer(0); ann=ann_ds.GetLayer(0)
byid=defaultdict(list)
for x in line: byid[x.GetField('ROSEN_N')].append(x.GetField('ROSEN_K'))
counts=Counter(); fails=[]; result_rows=[]
with ZipFile(pilot) as z, observations.open() as f:
 for row in csv.DictReader(f):
  k=int(row['pilot']); prefix=f'ES-M02-tool/test{k:02d}/'; meta=json.loads(z.read(prefix+'audit.json')); a,d,b,e,c,q=map(float,z.read(prefix+'registered.pgw').decode().split())
  pic=Image.open(io.BytesIO(z.read(prefix+'registered.png')))
  ft=ann.GetFeature(int(row['annotation_fid'])); g=ft.GetGeometryRef(); x,y=g.GetX(),g.GetY(); i,j=(x-c)/a,(y-q)/e
  assert (0<=i<pic.width and 0<=j<pic.height and d==b==0)
  vals=byid[ft.GetField('ROSEN_N')]; counts['n_observations']+=1
  same=bool(vals) and set(vals)=={ft.GetField('ROSEN_K')} and row['observed_image_label']==ft.GetField('ROSEN_K'); counts['n_exact_both']+=int(same)
  counts['n_pilot1' if k==1 else 'n_pilot2']+=1
  assert meta['center_record']['year']==2026 and meta['center_record']['map_type']=='fixed_asset_tax'
  result_rows.append((k,same, len(vals),meta['status']))
  if not same: fails.append((k,row['annotation_fid']))
public={'status':'supporting_display_scale_evidence_not_final_authority','comparison':'independent manual screenshot text vs ROSN_ANN.ROSEN_K and all ROSN_LIN.ROSEN_K entries sharing ROSEN_N','source_sha256':sha(source),'pilot_zip_sha256':sha(pilot),'observations_sha256':sha(observations),'observations':dict(counts),'n_distinct_pilots':len({v[0] for v in result_rows}),'n_fail':len(fails),'pilot_review_status':sorted({v[3] for v in result_rows}),'limitations':['purposive clear labels, not statistically random; two spatially overlapping pilot images','visual field-scale check, not legal declaration or spatial accuracy validation','map type and year from existing sidecar (share_url empty), not independently recovered from image','official source does not define field unit; national-map legend shows yen per square metre','private detailed observations and overlays must not be posted publicly']}
output.write_text(json.dumps(public,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(public,ensure_ascii=False,indent=2))
