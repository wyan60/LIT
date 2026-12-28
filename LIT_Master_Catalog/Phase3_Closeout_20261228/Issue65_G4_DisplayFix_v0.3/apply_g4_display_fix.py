import json,hashlib,collections,subprocess,sys
from pathlib import Path
root=Path(sys.argv[1]).resolve() if len(sys.argv)>1 else Path('viewer').resolve()
assert (root/'base/LIT-AE/data/zones.geojson').is_file(), 'Specify parent viewer/ root'
aedir=root/'base/LIT-AE'
src=aedir/'data/zones.geojson'
es=root/'base/lit-es-viewer/data/z03_grid_boundary.geojson'
old=json.loads(src.read_text()); grid=json.loads(es.read_text()); by=collections.defaultdict(list)
for f in grid['features']:
    assert f['geometry']['type']=='Polygon'
    by[int(f['properties']['zone'])].append(f['geometry']['coordinates'])
assert len(old['features'])==32 and len(by)==31 and 3 not in by
out=[]
for f in old['features']:
    z=int(f['properties']['zone_code']); polys=by.get(z,[])
    g= {'type':'Polygon','coordinates':polys[0]} if len(polys)==1 else {'type':'MultiPolygon','coordinates':polys} if polys else None
    props=dict(f['properties']);props['display_only']=True;props['display_geometry_source']='ES z03_grid_boundary.geojson grouped by zone'
    out.append({'type':'Feature','properties':props, 'geometry':g})
disp={'type':'FeatureCollection','features':out}
p=aedir/'data/z03_grid_display_only.geojson';p.write_text(json.dumps(disp,ensure_ascii=False,separators=(',',':'))+'\n')
js=next((aedir/'assets').glob('index-*.js'));s=js.read_text(); orig=s
repls=[
('function My({map:e,meta:t,zones:n,index:r})','function My({map:e,meta:t,zones:n,index:r,displayZones:displayZones})'),
('if(a.size!==32)throw Error(`Zone geometry count mismatch`);let A=', 'if(a.size!==32)throw Error(`Zone geometry count mismatch`);let displayMap=new Map;for(let feature of displayZones.features){let key=`Z03_`+String(feature.properties.zone_code);if(!a.has(key)||displayMap.has(key))throw Error(`Display geometry identity mismatch: `+key);displayMap.set(key,feature)}if(displayMap.size!==32)throw Error(`Display geometry count mismatch`);let A='),
('let t=a.get(d);e.getSource(`region-highlight`).setData(Oy(t?[t]:[]))','let t=displayMap.get(d);e.getSource(`region-highlight`).setData(Oy(t&&t.geometry?[t]:[]))'),
('Promise.all([J8(`./data/grid_attributes.i32`,`buffer`),J8(`./data/zones.geojson`,`json`),J8(`./data/regions/index.json`,`json`)])','Promise.all([J8(`./data/grid_attributes.i32`,`buffer`),J8(`./data/zones.geojson`,`json`),J8(`./data/regions/index.json`,`json`),J8(`./data/z03_grid_display_only.geojson`,`json`)])'),
('let[e,t,n]=await Promise.all([J8(`./data/grid_attributes.i32`,`buffer`),J8(`./data/zones.geojson`,`json`),J8(`./data/regions/index.json`,`json`),J8(`./data/z03_grid_display_only.geojson`,`json`)]);','let[e,t,n,displayData]=await Promise.all([J8(`./data/grid_attributes.i32`,`buffer`),J8(`./data/zones.geojson`,`json`),J8(`./data/regions/index.json`,`json`),J8(`./data/z03_grid_display_only.geojson`,`json`)]);'),
('B8.addSource(`zones`,{type:`geojson`,data:t})','B8.addSource(`zones`,{type:`geojson`,data:t}),B8.addSource(`zones-display`,{type:`geojson`,data:displayData})'),
('id:`zone-halo`,type:`line`,source:`zones`','id:`zone-halo`,type:`line`,source:`zones-display`'),
('id:`zone-line`,type:`line`,source:`zones`','id:`zone-line`,type:`line`,source:`zones-display`'),
('W8=My({map:B8,meta:V8,zones:t,index:n})','W8=My({map:B8,meta:V8,zones:t,index:n,displayZones:displayData})'),
]
for a,b in repls:
 count=s.count(a)
 if count!=1:raise Exception(f'replace count {count} for {a[:100]}')
 s=s.replace(a,b,1)
js.write_text(s)
# add UI note and version hint, no other UI behavior changes
html=aedir/'index.html'
h=html.read_text();needle='セル値は元のUTM 10m格子から取得します。Z03境界の見た目と保存済み地域帰属は一致しない場合があります。'
assert needle in h
h=h.replace(needle,'セル値と地域カルテは既存のUTM10m格子・Z03地域IDから取得します。Z03の地図線と地域ハイライトのみ、ESと共通の格子由来表示用境界を使用しています。原Z03ポリゴンは保持しています。')
html.write_text(h)
# evidence record
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
record={'source_original_zones_sha256':sha(src),'source_ES_grid_sha256':sha(es),'derived_display_sha256':sha(p),'derived_features':len(out),'original_features':len(old['features']),'ES_source_features':len(grid['features']),'nonempty_zones':len(by),'empty_zone':3,'preserved_source_grid':True,'geometry_conversion':'ES grid polygon rings grouped by zone to 32 AE region identifiers; empty Z03-3 has null geometry; no coordinate reprojection','display_only_changed':['AE source JS zones-display draw layer','AE region-highlight geometry','AE index explanatory note'],'original_source_files_unchanged':True}
(root.parent/'G4_PATCH_AUDIT.json').write_text(json.dumps(record,ensure_ascii=False,indent=2))
assert s!=orig and p.exists()
print(json.dumps(record,ensure_ascii=False,indent=2))
