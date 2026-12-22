#!/usr/bin/env python3
"""Determine required JIS 3rd mesh nodes for all ROSN_LIN vertices, not price data."""
import os, json, hashlib, math, sys
import numpy as np
from osgeo import ogr
from pyproj import Transformer
p=sys.argv[1]
d=ogr.Open('/vsizip/'+os.path.abspath(p)+'/ROSN_LIN.SHP')
t=Transformer.from_crs(30169,4301,always_xy=True)
def lines(g):
    if g.GetGeometryName()=='LINESTRING': yield np.array(g.GetPoints())[:,:2]
    else:
        for i in range(g.GetGeometryCount()):yield from lines(g.GetGeometryRef(i))
def code(i,j):
    # lattice indices in 30'' lat,45'' lon from 100E, both land in JIS mesh.
    P, rem=divmod(i,80); U,V=divmod(rem,10)
    Q, rem=divmod(j,80); W,X=divmod(rem,10)
    return f'{P:02}{Q:02}{U}{W}{V}{X}'
mesh=set(); n=0
for f in d.GetLayer():
    for xy in lines(f.GetGeometryRef()):
        lon,lat=t.transform(xy[:,0],xy[:,1]);n+=len(lon)
        il=np.floor(lat*120).astype(int); jl=np.floor((lon-100)*80).astype(int)
        for i,j in zip(il,jl):
            mesh.update(code(i+a,j+b) for a in (0,1) for b in (0,1))
print(json.dumps({'source_sha256':hashlib.sha256(open(p,'rb').read()).hexdigest(),'vertex_count':n,'node_count':len(mesh),'required_mesh_min':min(mesh),'required_mesh_max':max(mesh),'required_mesh_codes':sorted(mesh)},indent=2))
