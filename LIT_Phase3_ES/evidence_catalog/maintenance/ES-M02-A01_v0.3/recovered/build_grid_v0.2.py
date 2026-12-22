import argparse, json
from pathlib import Path
import geopandas as gpd
from shapely.geometry import box
from shapely.ops import unary_union
p=argparse.ArgumentParser(); p.add_argument('boundary'); p.add_argument('--out',default='public/es-m02-grid.geojson'); p.add_argument('--code-field',default='N03_007'); a=p.parse_args()
g=gpd.read_file(a.boundary)
if g.crs is None: raise SystemExit('Boundary CRS missing; assign verified CRS first')
if a.code_field not in g: raise SystemExit(f'Missing code field: {a.code_field}; available {list(g.columns)}')
g=g.to_crs(32654); codes={'14207':'茅ヶ崎市','14321':'寒川町','14215':'海老名市'}; roi=box(354260,3915280,358570,3919300)
parts={}
for code,name in codes.items():
 s=g[g[a.code_field].astype(str).str.replace(r'\.0$','',regex=True)==code]
 if s.empty: raise SystemExit('Missing municipality '+code)
 parts[code]=unary_union(s.geometry.make_valid()).intersection(roi)
rows=[]
for i,x in enumerate(range(354260,358570,600)):
 for j,y in enumerate(range(3915280,3919300,320)):
  tile=box(x,y,x+600,y+320); clips={c:tile.intersection(v) for c,v in parts.items()}; valid={c:v for c,v in clips.items() if v.area>0}
  if not valid: continue
  rows.append(dict(id=f'M02-{i+1:02d}-{j+1:02d}',municipalities='・'.join(codes[c] for c in valid),target_m2=round(sum(v.area for v in valid.values())),cx=x+300,cy=y+160,geometry=unary_union(list(valid.values()))))
if not rows: raise SystemExit('No target intersections')
f=gpd.GeoDataFrame(rows,crs=32654); centers=gpd.GeoSeries(gpd.points_from_xy(f.cx,f.cy),crs=32654).to_crs(4326); f['lon']=centers.x; f['lat']=centers.y; f=f.drop(columns=['cx','cy']).to_crs(4326); out=Path(a.out); out.parent.mkdir(parents=True,exist_ok=True); f.to_file(out,driver='GeoJSON'); print(f'{len(f)} tiles -> {out}')
