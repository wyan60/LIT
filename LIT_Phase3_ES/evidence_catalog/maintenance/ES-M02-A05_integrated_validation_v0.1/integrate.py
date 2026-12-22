"""Read prior accepted archive bytes, combine without rerunning any spatial calculation."""
import csv, json, hashlib, sqlite3, zipfile, math, collections, base64, sys
from pathlib import Path
import numpy as np
from osgeo import gdal,ogr,osr
gdal.UseExceptions();ogr.UseExceptions()
root=Path(sys.argv[1]);cfg=json.loads((root/'config.json').read_text());out=Path(cfg['output']);out.mkdir(exist_ok=False)
dirs={k:Path(v) for k,v in cfg['source_dirs'].items()}; ar={k:Path(v) for k,v in cfg['archives'].items()}
prefix={'A02':'GIS_and_report/','A03':'GIS_and_report/','PR03':'correction/','A04':'GIS_and_report/'}
files={'A02':['Z03_totals_PRIVATE.csv','candidate_landscape16_GH50_GH75_PRIVATE.tif','candidate_polygon_ids_GH50_GH75_PRIVATE.tif','homogeneous_polygons_candidates_PRIVATE.gpkg','class_legend_DIAGNOSTIC.csv','summary_PRIVATE.json'],'A03':['Z03_PR_PRIVATE.csv','GH50_polygon_PR_PRIVATE.csv','GH75_polygon_PR_PRIVATE.csv','scenario_summary_PRIVATE.csv'],'PR03':['Z03_PR03_REPLACEMENT_PRIVATE.csv','GH50_polygon_PR03_REPLACEMENT_PRIVATE.csv','GH75_polygon_PR03_REPLACEMENT_PRIVATE.csv','SUMMARY_PRIVATE.json'],'A04':['Z03_EN_PRIVATE.csv','GH50_polygon_EN_PRIVATE.csv','GH75_polygon_EN_PRIVATE.csv','GFA_use_size_dual_series_PRIVATE.csv','K14_Z03_ENVIRONMENT_REUSE_PRIVATE.csv','K14_Z03_EN01_EN02_EN03_REUSE_PRIVATE.json','SUMMARY_PRIVATE.json']}
def info(p):return {'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
manifest={'stage':cfg['stage'],'version':cfg['version'],'config':info(root/'config.json'),'code':info(Path(__file__)),'environment':{'python':sys.version,'GDAL':gdal.VersionInfo(),'numpy':np.__version__},'inputs':{str(p):info(p) for p in [*ar.values(),Path(cfg['landscape']),Path(cfg['zones']),*(dirs[k]/f for k,ff in files.items() for f in ff)]},'reuse':files,'reference_commit':cfg['reference_commit']}
(root/'INPUT_MANIFEST.json').open('x').write(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
checks=[]
def check(label,ok,detail=None):
 checks.append({'check':label,'pass':bool(ok),'detail':detail});assert ok,label
def equal(a,b):return math.isclose(a,b,rel_tol=1e-10,abs_tol=1e-6)
for k,ff in files.items():
 with zipfile.ZipFile(ar[k]) as z:
  for f in ff:check('archive byte match '+k+'/'+f,z.read(prefix[k]+f)==(dirs[k]/f).read_bytes())
def read(k,f):return list(csv.DictReader((dirs[k]/f).open(encoding='utf-8-sig')))
def js(k,f):return json.loads((dirs[k]/f).read_text())
def val(r,key):
 v=r.get(key)
 return None if v is None or v=='' else float(v)
def writecsv(path,rows):
 with (out/path).open('x',encoding='utf-8-sig',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
d=gdal.Open(cfg['landscape']);zds=gdal.Open(cfg['zones']);pds=gdal.Open(str(dirs['A02']/'candidate_polygon_ids_GH50_GH75_PRIVATE.tif'));cds=gdal.Open(str(dirs['A02']/'candidate_landscape16_GH50_GH75_PRIVATE.tif'))
w,h=d.RasterXSize,d.RasterYSize;gt=d.GetGeoTransform();shape=(w,h,gt,'32654')
for q in [d,zds,pds,cds]:check('grid alignment '+q.GetDescription(),(q.RasterXSize,q.RasterYSize,q.GetGeoTransform(),q.GetSpatialRef().GetAuthorityCode(None))==shape)
valid=d.GetRasterBand(3).ReadAsArray()!=65535;z=zds.ReadAsArray();pid=pds.ReadAsArray();cl=cds.ReadAsArray();check('valid cells',valid.sum()==167245,int(valid.sum()))
series=['Z03','GH50_polygon','GH75_polygon']; grids=[z,pid[0],pid[1]]
labels={int(x['diagnostic_code']):x['label'] for x in read('A02','class_legend_DIAGNOSTIC.csv')}
units={};ec={}
for r in read('A02','Z03_totals_PRIVATE.csv'):
 i=int(r['zone_id']);a=float(r['area_m2']);units[('Z03',i)]={'area_m2':a,'cells':int(r['contributing_cells']),'class_code':None,'label':f'Z03 {i}','official_area_m2':float(r['official_area_m2']),'within50m_area_m2':float(r['within50m_area_m2']),'within100m_area_m2':float(r['within100m_area_m2']),'distance_mean_m':val(r,'distance_area_weighted_mean_m')}
 ec[('Z03',i)]={'mean':val(r,'raw_price_area_weighted_mean'),'stock':val(r,'conditional_JPY_stock_if_raw_JPY_m2'),'rent5':val(r,'conditional_JPY_year_rent_5pct')}
g=ogr.Open(str(dirs['A02']/'homogeneous_polygons_candidates_PRIVATE.gpkg'))
for k,ln in [('GH50_polygon','gh50'),('GH75_polygon','gh75')]:
 l=g.GetLayerByName(ln)
 for f in l:
  i=f['pid'];cc=f['class_code'];a=f['area_m2'];units[(k,i)]={'area_m2':a,'cells':f['cells'],'class_code':cc,'label':labels[cc],'official_area_m2':a*f['official_pct']/100,'within50m_area_m2':a*f['within50_pct']/100,'within100m_area_m2':a*f['within100_pct']/100,'distance_mean_m':f['mean_dist_m']}
  ec[(k,i)]={'mean':f['raw_mean'],'stock':f['cond_jpy'],'rent5':f['rent5_jpy_y']}
for k,grid in zip(series,grids):
 ids,counts=np.unique(grid[valid],return_counts=True); observed=dict(zip(map(int,ids),map(int,counts)))
 expected={i:u['cells'] for (kk,i),u in units.items() if kk==k and u['cells']>0};check('unit ID and cell count '+k,observed==expected,{'units':len(expected),'cells':sum(expected.values())})
 check('area sum '+k,equal(sum(u['area_m2'] for (kk,i),u in units.items() if kk==k),valid.sum()*100))
 if k!='Z03':
  band=0 if k=='GH50_polygon' else 1
  combos=np.unique(np.stack([grid[valid],cl[band][valid]],1),axis=0);check('single class per polygon '+k,len(combos)==len(expected) and all(units[(k,int(i))]['class_code']==int(j) for i,j in combos))
# Explicit indicator and scenario metadata, distinct from the coefficient approval list.
metrics=[]
def metric(ind,key,label,unit,den,source,note,default=False,method='sum'):
 metrics.append(dict(indicator=ind,key=key,label=label,unit=unit,denominator=den,source=source,note=note,default=default,aggregation=method))
metric('EC-01','EC01_mean','路線価代理単価','raw 値/m² 仮定','land_area_m2','A02','単位・用途適用未承認。公式線/画像由来別の面積比と距離を別表示。',True,'weighted_mean')
metric('EC-01','EC01_stock','条件付き土地資産額','JPY 仮定','land_area_m2','A02','rawを円/m²と仮定する面積積。市場価格ではない。')
for rate in [3,5,7]:metric('EC-02',f'EC02_{rate}','期待地代 '+str(rate)+'%仮説','JPY/year 仮定','land_area_m2','A02',('5%の仮説はユーザー了承済。' if rate==5 else '感度シナリオ。')+'実測地代ではない。',rate==5)
prsc=read('A03','scenario_summary_PRIVATE.csv')
prnames={'PR01_Forest2024':'森林生産 2024候補','PR02_Paddy2015':'水田生産 2015基準','PR02_Paddy2024':'水田生産 2024感度','PR03_FieldLegacy':'露地畑 旧藤沢係数','PR04_GH_low':'施設農業 低仮説','PR04_GH_standard':'施設農業 中仮説','PR04_GH_high':'施設農業 高仮説','PR05_CommerceLegacy':'商業 旧藤沢係数','PR06_IndustryLegacy':'工業 旧藤沢係数'}
for r in prsc:
 ind=r['indicator'];k=r['scenario'];note=r['status']
 if ind=='PR-03':note='PR03 v0.1.1 H27露地面積再控除禁止。旧係数の分子は未解決、施設推計と合算禁止。'
 if ind in ['PR-05','PR-06']:note+='。他市町欠測、産出/売上/敷地分母は未承認。'
 if ind=='PR-04':note+='。AB屋根面積のみ。K19保留、C増分未評価。'
 metric(ind,k,prnames[k],'JPY/year','eligible_function_area_m2','PR03 v0.1.1' if ind=='PR-03' else 'A03',note,k not in ['PR02_Paddy2024','PR04_GH_low','PR04_GH_high'])
metric('EN-01','EN01','炭素ストック','t-C','forest_paddy_m2','A04','森林・水田のみ。全国転用候補。',True)
metric('EN-02','EN02_NID','森林年間吸収 2024 NID','t-CO2/year','forest_m2','A04','負値は純吸収、全国代理。地域時系列変化ではない。',True)
metric('EN-02','EN02_legacy','森林年間吸収 2012教材','t-CO2/year','forest_m2','A04','旧教材感度。負値は純吸収。')
metric('EN-01','EN01_K14','K14参照 炭素ストック','t-C','forest_paddy_m2','K14 archive','既存Z03結果のみ。A04別系列。')
metric('EN-02','EN02_K14','K14参照 2024 NID','t-CO2/year','forest_m2','K14 archive','既存Z03結果のみ。A04別系列。')
metric('EN-03','EN03','住宅年間CO2（K14）','t-CO2/year','household','K14 archive','2015主世帯×2023候補。K19保留。ポリゴン未配分。',True)
for q in ['Q1','median','Q3']:
 metric('EN-04','EN04_primary_'+q,'非住宅一次エネルギー '+q,'MJ/year','nonpure_res_excluded_GFA_m2','A04','専用住宅除外延床・混合含む分母。用途規模対応候補のみ。四分位シナリオ、信頼区間ではない。',q=='median')
 metric('EN-04','EN04_electric_'+q,'非住宅電力 '+q,'kWh/year','nonpure_res_excluded_GFA_m2','A04','一次エネルギーと加算禁止。燃料・供給者係数未確定。')
metric('EN-04','EN04_CO2','非住宅全燃料CO2','t-CO2/year','nonpure_res_excluded_GFA_m2','A04','全燃料・係数対応不足、欠測。')
# Read all existing source rows. PR03 old rows must be removed, not unioned.
pr={}; en={}
for k in series:
 for r in read('A03',k+'_PR_PRIVATE.csv'):
  if r['indicator']!='PR-03':pr[(k,int(r['unit_id']),r['scenario'])]=r
 for r in read('PR03',k+'_PR03_REPLACEMENT_PRIVATE.csv'):
  assert r['indicator']=='PR-03';pr[(k,int(r['unit_id']),r['scenario'])]=r
 for r in read('A04',k+'_EN_PRIVATE.csv'):en[(k,int(r['unit_id']))]=r
k14={ (int(x['zone']),x['item_id']):x for x in read('A04','K14_Z03_ENVIRONMENT_REUSE_PRIVATE.csv')}
k14j=js('A04','K14_Z03_EN01_EN02_EN03_REUSE_PRIVATE.json')
# Non-pure-residential (including mixed) GFA denominator from EXISTING allocated table, not geometry calculation.
nonpure=collections.defaultdict(float)
for r in read('A04','GFA_use_size_dual_series_PRIVATE.csv'):
 if int(r['h27_code']) not in [10,20]:
  for k,key in zip(series,['zone','GH50_pid','GH75_pid']):nonpure[(k,int(r[key]))]+=float(r['gfa_m2'])
data=[];vmap={}
def add(k,i,m,v,e=None,c=None,st=None):
 if units[(k,i)]['cells']==0:v=e=c=None;st='NO_CELLS'
 if e is not None and c is not None:checkcov= c>=-1e-6 and c<=e+max(1e-6,e*1e-10);assert checkcov,(k,i,m['key'],e,c)
 if v is not None:assert math.isfinite(v)
 if st is None:
  st='NOT_APPLICABLE' if e==0 else 'HOLD_MISSING' if v is None else 'PARTIAL_DIAGNOSTIC' if e is not None and c is not None and not equal(e,c) else 'DIAGNOSTIC'
 if v is None and st in ['DIAGNOSTIC','PARTIAL_DIAGNOSTIC']:raise ValueError('numeric status missing')
 row={'series':k,'unit_id':i,'indicator':m['indicator'],'metric_key':m['key'],'value':v,'unit':m['unit'],'eligible_quantity':e,'covered_quantity':c,'coverage_ratio':c/e if e is not None and e>0 and c is not None else None,'denominator':m['denominator'],'status':st,'scientific_approval':'NOT_APPROVED','source':m['source']}
 data.append(row);vmap[(k,i,m['key'])]=row
for (k,i),u in units.items():
 for m in metrics:
  key=m['key'];a=u['area_m2'];v=e=c=None;st=None
  if key=='EC01_mean':v=ec[(k,i)]['mean'];e=c=a
  elif key=='EC01_stock':v=ec[(k,i)]['stock'];e=c=a
  elif key.startswith('EC02_'):v=ec[(k,i)]['stock'];v=v*int(key.split('_')[1])/100 if v is not None else None;e=c=a
  elif key in prnames:
   r=pr.get((k,i,key))
   if r:v=val(r,'conditional_JPY_year');e=val(r,'eligible_m2');c=val(r,'coefficient_covered_m2')
   else:e=c=0
   if e and c==0:st='HOLD_MISSING'
   if v is not None and m['indicator'] in ['PR-03','PR-04','PR-05','PR-06']:st='HOLD_NUMERIC' if equal(e,c) else 'HOLD_NUMERIC_PARTIAL'
  elif key in ['EN01_K14','EN02_K14']:
   if k=='Z03':
    zz=k14j['legacy'][str(i)]['EN-01'] if key=='EN01_K14' else k14j['nid2026_EN02'][str(i)]
    v=zz['value'];e=zz.get('eligible_m2');c=zz.get('covered_m2');st='HISTORICAL_DIAGNOSTIC' if v is not None else 'NOT_APPLICABLE'
   else:st='HOLD_MISSING'
  elif key=='EN03':
   if k=='Z03':
    r=k14[(i,'EN-03')];basis=json.loads(r['activity_basis_json']);v=val(r,'value');e=basis.get('eligible') if basis else None;c=basis.get('covered') if basis else None;st='HOLD_NUMERIC' if v is not None else 'HOLD_MISSING'
   else:st='HOLD_MISSING'
  else:
   r=en.get((k,i),{})
   if key=='EN01':e=(val(r,'forest_m2') or 0)+(val(r,'paddy_m2') or 0);c=e;v=val(r,'EN01_t_C') if e>0 else None
   elif key.startswith('EN02_'):e=val(r,'forest_m2') or 0;c=e;v=val(r,'EN02_NID2024_t_CO2_year' if key=='EN02_NID' else 'EN02_legacy_t_CO2_year') if e>0 else None
   elif key.startswith('EN04_'):
    e=nonpure[(k,i)];c=0 if key=='EN04_CO2' else val(r,'GFA_numeric_conditional_m2') or 0
    src=key+'_MJ_year' if key.startswith('EN04_primary') else key+'_kWh_year'
    v=None if key=='EN04_CO2' else val(r,src)
    if key=='EN04_CO2':st='HOLD_MISSING'
  if e==0 and st is None:v=None
  add(k,i,m,v,e,c,st)
check('unique dense typed rows',len(data)==len(vmap)==len(units)*len(metrics),len(data))
check('no numerical EN03 polygon or EN04 CO2',all(r['value'] is None for r in data if (r['indicator']=='EN-03' and r['series']!='Z03') or r['metric_key']=='EN04_CO2'))
check('empty zone 3 all null',all(r['value'] is None and r['status']=='NO_CELLS' for r in data if r['series']=='Z03' and r['unit_id']==3))
# Independent reconciliation: each scenario across ALL three prior parallel paths, never add them.
groups=collections.defaultdict(list)
for r in data:groups[(r['series'],r['metric_key'])].append(r)
totals=[]
for m in metrics:
 tref=None
 for k in series:
  rr=groups[(k,m['key'])];vv=[r for r in rr if r['value'] is not None];ee=sum(r['eligible_quantity'] or 0 for r in rr);cc=sum(r['covered_quantity'] or 0 for r in rr)
  value=(sum(r['value']*r['eligible_quantity'] for r in vv)/sum(r['eligible_quantity'] for r in vv) if m['aggregation']=='weighted_mean' else sum(r['value'] for r in vv)) if vv else None
  totals.append(dict(series=k,metric_key=m['key'],indicator=m['indicator'],unit=m['unit'],value=value,eligible_quantity=ee if any(r['eligible_quantity'] is not None for r in rr) else None,covered_quantity=cc if any(r['covered_quantity'] is not None for r in rr) else None,coverage_ratio=cc/ee if ee else None,numeric_units=len(vv),null_units=len(rr)-len(vv)))
  if k=='Z03':tref=totals[-1]
  elif m['key'] not in ['EN01_K14','EN02_K14','EN03']:
   t=totals[-1];check('parallel totals '+m['key']+' '+k,all((t[q] is None and tref[q] is None) or (t[q] is not None and tref[q] is not None and equal(t[q],tref[q])) for q in ['value','eligible_quantity','covered_quantity']))
# Reconcile each source total, independent PR03 replacement, K14 not mixed with new EN01/02.
t={x['metric_key']:x for x in totals if x['series']=='Z03'};a02=js('A02','summary_PRIVATE.json')['roi'];a04=js('A04','SUMMARY_PRIVATE.json');corr=js('PR03','SUMMARY_PRIVATE.json')
check('A02 EC stock equality',equal(t['EC01_stock']['value'],a02['conditional_JPY_stock_if_raw_JPY_m2']))
check('A02 EC 5% equality',equal(t['EC02_5']['value'],a02['conditional_JPY_year_rent_5pct']))
for r in prsc:
 key=r['scenario'];exp=corr['corrected_legacy_JPY_year'] if r['indicator']=='PR-03' else float(r['conditional_JPY_year']);check('PR exact '+key,equal(t[key]['value'],exp))
check('PR03 corrected area',equal(t['PR03_FieldLegacy']['eligible_quantity'],corr['corrected_area_m2']))
for key,src in [('EN01','EN01_t_C'),('EN02_NID','EN02_NID2024_t_CO2_year'),('EN02_legacy','EN02_legacy_t_CO2_year'),('EN04_primary_median','EN04_primary_median_MJ_year'),('EN04_electric_median','EN04_electric_median_kWh_year')]:check('A04 exact '+key,equal(t[key]['value'],a04['new'][src]))
check('EN03 K14 unchanged',equal(t['EN03']['value'],a04['legacy_reuse']['EN-03']))
# Validation review candidates: deterministic, not independent ground truth or probability sample.
# Largest polygon by class, extreme units by coverage and no-data; no arbitrary accept threshold.
samples=[]
def pick(reason,k,i):
 u=units[(k,i)];grid=grids[series.index(k)];yy,xx=np.where(valid&(grid==i))
 if len(xx)==0:return
 center=np.argmin((xx-xx.mean())**2+(yy-yy.mean())**2);x=int(xx[center]);y=int(yy[center])
 srs=osr.SpatialReference();srs.ImportFromEPSG(32654);srs.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER);dst=osr.SpatialReference();dst.ImportFromEPSG(4326);dst.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER);tr=osr.CoordinateTransformation(srs,dst)
 lon,lat,_=tr.TransformPoint(gt[0]+(x+.5)*10,gt[3]-(y+.5)*10)
 samples.append(dict(reason=reason,series=k,unit_id=i,class_code=u['class_code'],unit_area_m2=u['area_m2'],col=x,row=y,longitude=lon,latitude=lat,EC_official_area_share=u['official_area_m2']/u['area_m2'],distance_mean_m=u['distance_mean_m'],PR03_coverage=vmap[(k,i,'PR03_FieldLegacy')]['coverage_ratio'],EN04_coverage=vmap[(k,i,'EN04_primary_median')]['coverage_ratio'],review_status='PROPOSED_NOT_REFERENCE_TRUTH'))
for cc in sorted(labels):
 cand=[(u['area_m2'],i) for (k,i),u in units.items() if k=='GH50_polygon' and u['class_code']==cc]
 if cand:pick('各景観区分の面積最大代表（目視・機能確認）','GH50_polygon',max(cand)[1])
zs=[(i,u) for (k,i),u in units.items() if k=='Z03' and u['area_m2']>0]
pick('公式線由来割合最低（地価出典リスク）','Z03',min(zs,key=lambda p:p[1]['official_area_m2']/p[1]['area_m2'])[0])
pick('平均最近傍距離最大（地価距離リスク）','Z03',max(zs,key=lambda p:p[1]['distance_mean_m'])[0])
for key,reason in [('PR03_FieldLegacy','露地係数未対応面積最大'),('EN04_primary_median','エネルギー未対応延床最大')]:
 pick(reason,'Z03',max(zs,key=lambda p:(vmap[('Z03',p[0],key)]['eligible_quantity'] or 0)-(vmap[('Z03',p[0],key)]['covered_quantity'] or 0))[0])
writecsv('evaluation_units_PRIVATE.csv',[dict(series=k,unit_id=i,**u) for (k,i),u in units.items()]);writecsv('evaluation_values_PRIVATE.csv',data);writecsv('parallel_totals_PRIVATE.csv',totals);writecsv('review_samples_PRIVATE.csv',samples)
# SQLite for future MapLibre integration. Composite PK protects multiple series and variants.
db=sqlite3.connect(out/'evaluation_PRIVATE.sqlite')
for name,rows,pk in [('units',[dict(series=k,unit_id=i,**u) for (k,i),u in units.items()],['series','unit_id']),('metrics',metrics,['key']),('values_long',data,['series','unit_id','metric_key']),('parallel_totals',totals,['series','metric_key']),('review_samples',samples,[])]:
 fields=list(rows[0]);sqltype=lambda col:'REAL' if any(isinstance(r[col],float) for r in rows if r[col] is not None) else ('INTEGER' if any(isinstance(r[col],int) for r in rows if r[col] is not None) else 'TEXT')
 db.execute('CREATE TABLE '+name+' ('+','.join('"'+f+'" '+sqltype(f) for f in fields)+((',PRIMARY KEY('+','.join('"'+f+'"' for f in pk)+')') if pk else '')+')')
 db.executemany('INSERT INTO '+name+' VALUES('+','.join('?' for f in fields)+')',[[r[f] for f in fields] for r in rows])
db.commit();check('SQLite integrity',db.execute('PRAGMA integrity_check').fetchone()[0]=='ok');check('SQLite composite result count',db.execute('SELECT COUNT(*) FROM values_long').fetchone()[0]==len(data));db.close()
# Compact offline viewer payload. No proprietary basemap or external network dependency.
payload={'w':w,'h':h,'transform':gt,'crs':'EPSG:32654','metrics':metrics,'series':series,'grid':{},'data':{},'totals':totals,'samples':samples}
for k,grid in zip(series,grids):
 payload['grid'][k]=base64.b64encode(np.where(valid,grid,0).astype('<u2').tobytes()).decode()
 payload['data'][k]={str(i):{'u':u,'m':[[vmap[(k,i,m['key'])][q] for q in ['value','eligible_quantity','covered_quantity','status']] for m in metrics]} for (kk,i),u in units.items() if kk==k}
(out/'viewer_payload_PRIVATE.json').write_text(json.dumps(payload,ensure_ascii=False,separators=(',',':'),allow_nan=False))
summary={'stage':cfg['stage'],'version':cfg['version'],'unit_counts':{k:sum(kk==k for kk,i in units) for k in series},'valid_cells':int(valid.sum()),'metric_variants':len(metrics),'indicators':len(set(m['indicator'] for m in metrics)),'result_rows':len(data),'checks':checks,'check_pass_count':sum(x['pass'] for x in checks),'review_samples':len(samples),'metric_notes':metrics,'totals':totals,'scope':'Technical integration diagnostics only; no scientific approval or normalized/composite index; existing data preserved.'}
(out/'VALIDATION_PRIVATE.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2,allow_nan=False))
for k,v in manifest['inputs'].items():assert info(Path(k))==v
print(json.dumps({k:summary[k] for k in ['unit_counts','valid_cells','metric_variants','indicators','result_rows','check_pass_count','review_samples']},ensure_ascii=False))
