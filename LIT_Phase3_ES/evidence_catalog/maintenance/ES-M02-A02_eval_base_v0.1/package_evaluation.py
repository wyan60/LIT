"""Package the new evaluation outputs, not the reused private inputs."""
import json,hashlib,zipfile,sys,csv
from pathlib import Path
cfg=Path(sys.argv[1]);c=json.loads(cfg.read_text());base=cfg.parent;out=Path(c['output']);r2=Path(c['output']+'_report_r2');r1=Path(c['output']+'_report_r1')
pub=base/'public_r2';dest=Path('private_delivery_eval_base_v01');dest.mkdir(exist_ok=False)
def meta(p):return {'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
original=json.loads((base/'INPUT_MANIFEST.json').read_text());assert meta(Path(c['frozen_surface']))==original['inputs']['frozen_surface']
paths={}
for p in out.iterdir():
 if p.is_file() and p.name not in ('TECHNICAL_REPORT_JA.html','TECHNICAL_REPORT_JA.md'):paths['GIS_and_report/'+p.name]=p
for p in r2.rglob('*'):
 if p.is_file():paths['GIS_and_report/'+str(p.relative_to(r2))]=p
# Prior report and changed originals retain provenance, without duplicate unchanged images.
for n in ('TECHNICAL_REPORT_JA.html','TECHNICAL_REPORT_JA.md'):paths['report_draft/'+n]=out/n
for n in ('class_price_index_PRIVATE.png','zone_price_index_PRIVATE.png'):paths['report_draft/figures/'+n]=out/'figures'/n
for p in r1.rglob('*'):
 if p.is_file():paths['report_r1_failed/'+str(p.relative_to(r1))]=p
for p in base.iterdir():
 if p.is_file():paths['workflow/'+p.name]=p
for p in (base/'inputs').iterdir():paths['workflow/inputs/'+p.name]=p
for p in pub.iterdir():
 if p.is_file():paths['public_report/'+p.name]=p
manifest={k:meta(p) for k,p in paths.items()}
run={'stage':'ES-M02-A02','version':'0.1-diagnostic','report_revision':'r2','inputs':original,'runs':[{'script':'prepare_manifest.py','exit':0,'log':'prepare_manifest.log'},{'script':'evaluate_base.py','exit':0,'log':'evaluate_base.log','validation':'area and raw-times-area conservation; frozen surface unmodified'},{'script':'make_report.py','exit':0,'log':'make_report.log','validation':'readback 14519 valid geometries and static images'},{'script':'finalize_report_r1.py','exit':1,'log':'finalize_report_r1.log','reason':'GDAL borrowed raster band invalid after temporary dataset destruction; presentation only'},{'script':'finalize_report_r2.py','exit':0,'log':'finalize_report_r2.log','validation':'fixed dataset lifetime; static report verification; figure review'},{'script':'package_evaluation.py','exit':'recorded externally after success','log':'package_evaluation.log'}],'all_members_hashes':manifest,'reuse':'old price and original data untouched; old source geojson already stored; no duplicate source archives','browser_render':'HOLD Chromium binary unavailable; decoded images and links verified; figures visually reviewed','approval':'all economic amounts conditional; no new approved unit, price, land use or distance threshold'}
zpath=dest/'ES-M02-A02_PRIVATE_evaluation_base_v0.1.zip'
with zipfile.ZipFile(zpath,'x',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for n,p in paths.items():z.write(p,n)
 z.writestr('RUN_MANIFEST.json',json.dumps(run,indent=2,ensure_ascii=False))
 z.writestr('README.txt','PRIVATE RESEARCH ONLY. Open GIS_and_report/TECHNICAL_REPORT_JA.html. GIS outputs in GIS_and_report, EPSG:32654. Two alternative polygons are not additive; values conditional; no formal price approval. Frozen road surface is not recopied.')
with zipfile.ZipFile(zpath) as z:
 assert z.testzip() is None
 for n,v in manifest.items():
  b=z.read(n);assert len(b)==v['bytes'] and hashlib.sha256(b).hexdigest()==v['sha256']
htmlpath=dest/'ES-M02-A02_PRIVATE_evaluation_report_v0.1.html';htmlpath.write_bytes((r2/'TECHNICAL_REPORT_JA.html').read_bytes())
print(json.dumps({'members':len(manifest)+2,'archive':meta(zpath),'html':meta(htmlpath),'frozen_unchanged':True},ensure_ascii=False))
