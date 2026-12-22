import json,sys,hashlib
from pathlib import Path
from osgeo import gdal
import numpy as np
p=Path(sys.argv[1]);cfg=json.loads(p.read_text())
def info(q):
 q=Path(q);return {'bytes':q.stat().st_size,'sha256':hashlib.sha256(q.read_bytes()).hexdigest()}
x={'date_jst':'2026-12-22','stage':cfg['stage'],'version':cfg['version'],'inputs':{k:info(v) for k,v in cfg['inputs'].items()},'config_sha256':info(p)['sha256'],'code_sha256':info(p.parent/'evaluate_productivity.py')['sha256'],'environment':{'python':sys.version,'gdal':gdal.VersionInfo(),'numpy':np.__version__},'reuse':'A02 previously validated grid, GH fractional area, candidate polygon IDs, C11 previously validated H27 land use raster; NEW H27 municipality attribution only'}
(p.parent/'INPUT_MANIFEST.json').open('x').write(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
print('Input manifest saved before evaluation:',len(x['inputs']),'items')
