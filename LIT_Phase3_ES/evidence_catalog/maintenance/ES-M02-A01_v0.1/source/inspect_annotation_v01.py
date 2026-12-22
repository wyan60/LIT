#!/usr/bin/env python3
"""Inspect source annotation schema and value correspondence. Private diagnostic."""
from osgeo import ogr
from pathlib import Path
import sys, json, hashlib
p=Path(sys.argv[1]).resolve()
for stem in ['ROSN_LIN','ROSN_ANN','ROSN_SYM','HYOJ_ANN']:
    ds=ogr.Open(f'/vsizip/{p}/{stem}.SHP')
    if ds is None:
        print('FAILED',stem); continue
    l=ds.GetLayer(0); df=l.GetLayerDefn(); print(stem, l.GetFeatureCount())
    print([(df.GetFieldDefn(i).GetName(),df.GetFieldDefn(i).GetTypeName(),df.GetFieldDefn(i).GetWidth()) for i in range(df.GetFieldCount())])
    for j,f in enumerate(l):
        print(f.GetFID(), f.items())
        if j>=2: break
