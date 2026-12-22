#!/usr/bin/env python3
"""Render private candidate annotation alignment using existing pilot's world file; no geometry refit."""
from osgeo import ogr
from PIL import Image,ImageDraw,ImageFont
from pathlib import Path
from zipfile import ZipFile
import sys,io,csv
source=Path(sys.argv[1]).resolve(); pilot=Path(sys.argv[2]).resolve(); dest=Path(sys.argv[3]).resolve()
dest.mkdir(exist_ok=True)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',15)
with ZipFile(pilot) as z:
 for k in (1,2):
  pref=f'ES-M02-tool/test{k:02d}/registered'
  with z.open(pref+'.png') as f: im=Image.open(io.BytesIO(f.read())).convert('RGB')
  pg=[float(x) for x in z.read(pref+'.pgw').decode().split()]; a,d,b,e,c,f=pg
  assert d==b==0
  im.save(dest/f'test{k:02d}_source.png')
  dr=ImageDraw.Draw(im); ds=ogr.Open(f'/vsizip/{source}/ROSN_ANN.SHP'); layer=ds.GetLayer(0); rows=[]
  for ft in layer:
   g=ft.GetGeometryRef(); x,y=g.GetX(),g.GetY(); i,j=(x-c)/a,(y-f)/e
   if not (15<=i<im.width-15 and 15<=j<im.height-15): continue
   s=str(ft.GetField('ROSEN_K')); dr.ellipse((i-3,j-3,i+3,j+3),outline='yellow',width=2);dr.text((i+4,j+10),s,fill='magenta',stroke_fill='white',stroke_width=1,font=font)
   rows.append([ft.GetFID(),ft.GetField('ROSEN_N'),s,i,j])
  im.save(dest/f'test{k:02d}_annotated.png')
  with open(dest/f'test{k:02d}_candidate_points_PRIVATE.csv','w') as fh: w=csv.writer(fh); w.writerow(['fid','rosen_n','rosen_k_raw','pixel_x','pixel_y']); w.writerows(rows)
  print(k, im.size, len(rows))
