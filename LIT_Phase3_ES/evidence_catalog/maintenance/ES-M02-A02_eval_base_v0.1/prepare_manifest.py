"""Read-only verify frozen surface and original grid before any new evaluation."""
import sys,json,hashlib,zipfile,platform
from pathlib import Path
from osgeo import gdal
import numpy as np, scipy
cfg=Path(sys.argv[1]); c=json.loads(cfg.read_text())
def receipt(p): return {'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
paths={k:Path(c[k]) for k in ('landscape','zones','frozen_surface','frozen_readback_zip','gh_archive','unit_evidence','crosswalk','coefficient_register','indicators')}
receipts={k:receipt(p) for k,p in paths.items()}
with zipfile.ZipFile(paths['frozen_readback_zip']) as z:
 m=json.loads(z.read('workflow/RUN_MANIFEST.json'))
 assert receipts['landscape']==m['inputs']['landscape']
 assert receipts['zones']==m['inputs']['zones']
 b=z.read('GIS_and_report/'+paths['frozen_surface'].name)
 assert hashlib.sha256(b).hexdigest()==receipts['frozen_surface']['sha256']
 assert len(b)==receipts['frozen_surface']['bytes']
 assert receipts['frozen_surface']==m['output_hashes'][paths['frozen_surface'].name]
with zipfile.ZipFile(paths['gh_archive']) as z:
 assert z.testzip() is None
 b=z.read(c['gh_member']); receipts['gh_member']={'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
manifest={'date_jst':'2026-12-22','inputs':receipts,'config':receipt(cfg),'code':receipt(cfg.parent/'evaluate_base.py'),'environment':{'python':platform.python_version(),'gdal':gdal.VersionInfo(),'numpy':np.__version__,'scipy':scipy.__version__},'frozen_checks':'PASS original v0.8 manifest landscape and zones; frozen surface stored and hashed byte equal','source_evidence':{'fujisawa_definition':'https://www.city.fujisawa.kanagawa.jp/sisanzei/kurashi/zekin/koteshisan/hyokagaku.html','recpas_guide':'https://www.recpas.or.jp/new/jigyo/report_web/shiori/R8shioriweb.pdf#page=17','fujisawa_data':'https://www.city.fujisawa.kanagawa.jp/sisanzei/kurashi/zekin/koteshisan/rosenka.html','prior_10_display_comparison':'ES-M02-A01_v0.1/source/price_unit_evidence_aggregate.json'},'status':'PRECALCULATION_ONLY'}
p=cfg.parent/'INPUT_MANIFEST.json'
with p.open('x') as f:json.dump(manifest,f,indent=2,ensure_ascii=False)
print('PRECALC PASS',len(receipts),'inputs; frozen raster and landscape/zones unchanged')
