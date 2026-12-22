from pathlib import Path
import csv,json,hashlib,zipfile,base64,collections,math
import numpy as np
D=Path(__file__).parent
cfg=json.loads((D/'config.json').read_text())
src=Path(cfg['input_dir']);out=Path(cfg['output_dir'])
assert not any(out.iterdir()),'output already exists: no overwrite'
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
checks=[]
def check(name,b):
 checks.append({'check':name,'pass':bool(b)})
 if not b: raise AssertionError(name)
def eq(a,b):return a is None and b is None or a is not None and b is not None and abs(a-b)<=max(1e-6,abs(b)*1e-10)
def num(s):return float(s) if s!='' else None
def write(n,rows):
 with (out/n).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def read(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
archive=Path(cfg['archive'])
check('A05 pinned archive hash',sha(archive)==cfg['archive_sha256'])
members=['viewer_payload_PRIVATE.json','parallel_totals_PRIVATE.csv','evaluation_units_PRIVATE.csv','evaluation_values_PRIVATE.csv','VALIDATION_PRIVATE.json','review_samples_PRIVATE.csv']
manifest={'archive':archive.name,'archive_sha256':sha(archive),'members':{}}
with zipfile.ZipFile(archive) as z:
 for n in members:
  b=(src/n).read_bytes();check('A05 exact archive member '+n,b==z.read(n));manifest['members'][n]={'bytes':len(b),'sha256':sha(src/n)}
(D/'INPUT_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
p=json.loads((src/'viewer_payload_PRIVATE.json').read_text())
metrics=p['metrics'];series=p['series'];check('series',series==cfg['series'])
grid={k:np.frombuffer(base64.b64decode(p['grid'][k]),dtype='<u2').reshape(p['h'],p['w']) for k in series}
check('common valid mask',all(np.array_equal(grid[k]>0,grid['Z03']>0) for k in series))
check('valid cells',int((grid['Z03']>0).sum())==167245)
orig={(r['series'],r['metric_key']):r for r in read(src/'parallel_totals_PRIVATE.csv')}
def combine(rows,m):
 vals=[(v,e) for v,e,c,s in rows if v is not None];es=[e for v,e,c,s in rows if e is not None];cs=[c for v,e,c,s in rows if c is not None]
 e=math.fsum(es) if es else None;c=math.fsum(cs) if cs else None
 v=(math.fsum(v*e for v,e in vals)/math.fsum(e for v,e in vals) if m['aggregation']=='weighted_mean' else math.fsum(v for v,e in vals)) if vals else None
 return v,e,c,len(vals),len(rows)-len(vals),dict(collections.Counter(s for v,e,c,s in rows))
groups={};profiles=[];units=[]
for k in series:
 d=p['data'][k];g=collections.defaultdict(list)
 for id,r in d.items():g[int(id) if k=='Z03' else int(r['u']['class_code'])].append(r)
 groups[k]=g
 check(k+' group count',len(g)==(32 if k=='Z03' else 16))
 check(k+' area conservation',eq(math.fsum(x['u']['area_m2'] for rr in g.values() for x in rr),16724500))
 for id,rr in sorted(g.items()):
  area=math.fsum(x['u']['area_m2'] for x in rr);label=rr[0]['u']['label'] if k!='Z03' else 'Z03 '+str(id)
  official=math.fsum(x['u']['official_area_m2'] for x in rr)
  units.append(dict(series=k,profile_id=id,label=label,area_m2=area,area_ha=area/1e4,polygon_count=len(rr) if k!='Z03' else None,cell_count=round(area/100),official_area_share=official/area if area else None,road_mean_distance_m=math.fsum(x['u']['area_m2']*(x['u']['distance_mean_m'] or 0) for x in rr)/area if area else None))
  for i,m in enumerate(metrics):
   v,e,c,n,nn,states=combine([x['m'][i] for x in rr],m)
   profiles.append(dict(series=k,profile_id=id,label=label,area_ha=area/1e4,indicator=m['indicator'],metric_key=m['key'],metric_label=m['label'],unit=m['unit'],denominator=m['denominator'],value=v,eligible_quantity=e,covered_quantity=c,coverage_ratio=c/e if e and c is not None else None,diagnostic_value_per_land_ha=v/(area/1e4) if v is not None and area and m['aggregation']=='sum' else None,value_per_covered_quantity=v/c if v is not None and c and m['aggregation']=='sum' else None,numeric_units=n,null_units=nn,input_status_counts=json.dumps(states,ensure_ascii=False,sort_keys=True),scientific_approval='NOT_APPROVED',source=m['source']))
 # Re-aggregate group sums using group denominators instead of counting polygons; verify all 27 against A05
 for i,m in enumerate(metrics):
  rr=[r for r in profiles if r['series']==k and r['metric_key']==m['key']]
  v,e,c,n,nn,s=combine([(r['value'],r['eligible_quantity'],r['covered_quantity'],'group') for r in rr],m)
  old=orig[k,m['key']]
  check(k+' '+m['key']+' total/eligible/covered',all(eq(a,num(old[b])) for a,b in [(v,'value'),(e,'eligible_quantity'),(c,'covered_quantity')]))
# Construct exact Z03 × hard-class cross-tab from existing 10m IDs, not a proportional allocation of indicator values
cross=[];class_grid={}
for k in series[1:]:
 lookup=np.zeros(int(grid[k].max())+1,np.int32)
 for id,u in p['data'][k].items():lookup[int(id)]=u['u']['class_code']
 a=lookup[grid[k]];class_grid[k]=a;codes=sorted(groups[k])
 for z in range(1,33):
  den=int((grid['Z03']==z).sum())
  for code in codes:
   n=int(((grid['Z03']==z)&(a==code)).sum())
   cross.append(dict(series=k,zone_id=z,class_code=code,cell_count=n,area_ha=n/100,zone_area_share=n/den if den else None))
  check(k+' zone '+str(z)+' cross-tab conserved',sum(r['cell_count'] for r in cross if r['series']==k and r['zone_id']==z)==den)
 for code in codes:
  check(k+' class '+str(code)+' cross-tab conserved',sum(r['cell_count'] for r in cross if r['series']==k and r['class_code']==code)==round(sum(x['u']['area_m2'] for x in groups[k][code])/100))
change=class_grid[series[1]]!=class_grid[series[2]]
transition=[]
for a in sorted(groups[series[1]]):
 for b in sorted(groups[series[2]]):
  n=int(((class_grid[series[1]]==a)&(class_grid[series[2]]==b)).sum())
  if n:transition.append(dict(GH50_class=a,GH75_class=b,cell_count=n,area_ha=n/100))
check('cross-case transition total',sum(r['cell_count'] for r in transition)==167245)
# Sensitivity per class and metric; keep null distinct, only differences for paired numeric values.
index={(r['series'],r['profile_id'],r['metric_key']):r for r in profiles}
diff=[]
for code in sorted(groups[series[1]]):
 for m in metrics:
  a=index[series[1],code,m['key']];b=index[series[2],code,m['key']]
  delta=lambda k:b[k]-a[k] if a[k] is not None and b[k] is not None else None
  diff.append(dict(class_code=code,label=a['label'],metric_key=m['key'],unit=m['unit'],GH50_area_ha=a['area_ha'],GH75_area_ha=b['area_ha'],area_delta_ha=delta('area_ha'),GH50_value=a['value'],GH75_value=b['value'],value_delta=delta('value'),GH50_density=a['diagnostic_value_per_land_ha'],GH75_density=b['diagnostic_value_per_land_ha'],density_delta=delta('diagnostic_value_per_land_ha'),GH50_coverage=a['coverage_ratio'],GH75_coverage=b['coverage_ratio'],coverage_delta=delta('coverage_ratio')))
check('EN03 no landscape disaggregation',all(r['value'] is None for r in profiles if r['series']!='Z03' and r['metric_key']=='EN03'))
check('EN04 CO2 all null',all(r['value'] is None for r in profiles if r['metric_key']=='EN04_CO2'))
check('empty zone maintained',all(r['value'] is None for r in profiles if r['series']=='Z03' and r['profile_id']==3))
check('profile unique key',len(index)==64*27)
for n,obj in manifest['members'].items():check('input unchanged '+n,sha(src/n)==obj['sha256'])
write('profile_values_PRIVATE.csv',profiles);write('profile_units_PRIVATE.csv',units);write('zone_class_composition_PRIVATE.csv',cross);write('GH50_GH75_sensitivity_PRIVATE.csv',diff);write('GH50_GH75_transition_PRIVATE.csv',transition)
# Carry forward existing review candidates; these are not reference truth.
samples=read(src/'review_samples_PRIVATE.csv')
for r in samples:
 col,row=int(r['col']),int(r['row']);r['Z03_id']=int(grid['Z03'][row,col]);r['GH50_class']=int(class_grid[series[1]][row,col]);r['GH75_class']=int(class_grid[series[2]][row,col])
 r['reference_truth']='NOT_ACQUIRED';r['observed_class']='';r['observed_function']='';r['reviewer']='';r['reference_date']='';r['reference_source']='';r['finding']=''
write('review_candidates_PRIVATE.csv',samples)
summary={'profile_groups':{k:len(g) for k,g in groups.items()},'profile_rows':len(profiles),'crosswalk_rows':len(cross),'GH_changed_cells':int(change.sum()),'GH_changed_ha':float(change.sum()/100),'review_candidates':len(samples),'checks':checks,'pass_count':sum(c['pass'] for c in checks),'scope':cfg['scope']}
(out/'VALIDATION_PRIVATE.json').write_text(json.dumps(summary,indent=2,ensure_ascii=False)+'\n')
print(json.dumps({k:v for k,v in summary.items() if k!='checks'},ensure_ascii=False))
