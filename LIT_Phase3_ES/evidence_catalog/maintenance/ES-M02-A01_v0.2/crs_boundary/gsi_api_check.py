#!/usr/bin/env python3
"""Independently compare public synthetic coordinates against GSI online software."""
import json,pathlib,sys,urllib.request,urllib.parse,math
from tky_grid_diagnostic import from_par,shifts
from pyproj import Geod
p=pathlib.Path
par,config,summary,priv=map(p,sys.argv[1:5]);c=json.loads(config.read_text())
rows=from_par(par);g=Geod(ellps='GRS80')
results=[];private=[]
for i,(lon,lat) in enumerate(c['synthetic_test_points_lonlat']):
    url=c['endpoint']+'?'+urllib.parse.urlencode({'outputType':'json','sokuti':1,'Place':1,'longitude':lon,'latitude':lat})
    try:
        with urllib.request.urlopen(url,timeout=15) as r: raw=r.read()
        data=json.loads(raw)
        private.append({'request':url,'response':data})
        obj=data.get('OutputData',data)
        if isinstance(obj,list):obj=obj[0]
        x=float(obj['longitude']);y=float(obj['latitude'])
        tx,ty=shifts([lon],[lat],rows)
        delta=g.inv(float(tx[0]),float(ty[0]),x,y)[2]
        results.append({'test':i+1,'delta_m':float(delta),'status':'ok'})
    except Exception as e:results.append({'test':i+1,'status':'failed','error':type(e).__name__+': '+str(e) })
priv.write_text(json.dumps(private,ensure_ascii=False,indent=2))
ok=[x['delta_m'] for x in results if x['status']=='ok']
out={'endpoint':c['endpoint'],'test_points_only_synthetic_not_road_vertices':True,'tests_attempted':len(results),'tests_successful':len(ok),'difference_max_m':max(ok) if ok else None,'difference_mean_m':sum(ok)/len(ok) if ok else None,'results':results,'caveat':'Independent software agreement, not geodetic ground-control precision.'}
summary.write_text(json.dumps(out,indent=2,ensure_ascii=False));print(json.dumps(out,indent=2));sys.exit(0 if len(ok)==len(results) else 1)
