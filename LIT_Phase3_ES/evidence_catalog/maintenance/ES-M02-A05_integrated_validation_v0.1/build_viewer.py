import gzip,base64,json
from pathlib import Path
p=Path('private_a05_v01');r=Path('ES-M02-A05_integrated_validation_v0.1')
s=(r/'viewer_template.html').read_text();b=(p/'viewer_payload_PRIVATE.json').read_bytes()
payload=base64.b64encode(gzip.compress(b,compresslevel=9,mtime=0)).decode()
assert gzip.decompress(base64.b64decode(payload))==b
assert s.count('__PAYLOAD__')==1
(p/'ES-M02-A05_PRIVATE_evaluation_viewer_v0.1.html').open('x').write(s.replace('__PAYLOAD__',payload))
print('gzip payload bytes',len(payload),'metric variants',len(json.loads(b)['metrics']))
