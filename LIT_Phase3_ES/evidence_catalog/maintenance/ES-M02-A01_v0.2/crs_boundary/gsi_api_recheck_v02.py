#!/usr/bin/env python3
"""Recompare saved API responses against the official complete Kanto parameter file.
First run used road-only subset and failed for third synthetic point. No repeat network calls.
"""
import sys,json,pathlib,zipfile,math,hashlib
from tky_grid_diagnostic import code,shifts
from pyproj import Geod
p=pathlib.Path
official,config,responses,summary=map(p,sys.argv[1:5])
assert not summary.exists()
c=json.loads(config.read_text())
r=json.loads(responses.read_text())
assert len(r)==len(c['synthetic_test_points_lonlat'])==3
nodes=set()
for lon,lat in c['synthetic_test_points_lonlat']:
    i,j=math.floor(lat*120),math.floor((lon-100)*80)
    nodes.update(code(i+di,j+dj) for di in [0,1] for dj in [0,1])
with zipfile.ZipFile(official) as z:
    assert z.testzip() is None
    raw=z.read(z.namelist()[0]).decode('ascii')
rows={}
for line in raw.splitlines():
    s=line.split()
    if len(s)==3 and s[0] in nodes:
        if s[0] in rows:raise ValueError("duplicate mesh")
        rows[s[0]]=float(s[1]),float(s[2])
assert set(rows)==nodes
g=Geod(ellps='GRS80');differences=[]
for i,((lon,lat),data) in enumerate(zip(c['synthetic_test_points_lonlat'],r)):
    obj=data['response']['OutputData']
    if isinstance(obj,list):obj=obj[0]
    x=float(obj['longitude']);y=float(obj['latitude'])
    tx,ty=shifts([lon],[lat],rows)
    differences.append(g.inv(float(tx[0]),float(ty[0]),x,y)[2])
out={'source_run':'gsi_api_check_summary.json','recheck_method':'saved GSI API responses vs official full Kanto ZIP','gsi_zip_sha256':hashlib.sha256(official.read_bytes()).hexdigest(),'cached_response_sha256':hashlib.sha256(responses.read_bytes()).hexdigest(),'synthetic_cases':len(differences),'matching_nodes':len(rows),'result_differences_m':differences,'maximum_difference_m':max(differences),'mean_difference_m':sum(differences)/len(differences),'caveat':'Numerical agreement at three synthetic locations, no independent field-ground-control accuracy; first run subset missing third test mesh, fixed by official full parameter file.'}
summary.write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
