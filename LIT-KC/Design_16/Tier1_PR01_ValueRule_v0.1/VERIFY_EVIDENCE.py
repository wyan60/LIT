#!/usr/bin/env python3
import sys,zipfile,hashlib,csv,io,json
sha=lambda b:hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(sys.argv[1]) as a02,zipfile.ZipFile(sys.argv[2]) as a03:
 assert a02.testzip() is None and a03.testzip() is None
 data=a02.read('workflow/inputs/baseline_snapshot.csv');m=json.loads(a03.read('workflow/INPUT_MANIFEST.json'))
 assert sha(data)==m['inputs']['baseline']['sha256']
 vid='VAL-11808141b5e4b03e3991803205efee8cf9da0b230a29bcdd652c4a4107ad1843'
 r=[x for x in csv.DictReader(io.StringIO(data.decode('utf-8-sig'))) if x['value_id']==vid]
 assert len(r)==1
 cfg=json.loads(a03.read('workflow/config.json'));s=next(x for x in cfg['scenarios'] if x['id']=='PR01_Forest2024')
 assert s['ids']==[vid];print(json.dumps({'value':r[0], 'scenario':s,'baseline_sha':sha(data)},ensure_ascii=False,indent=2))
