import argparse, pathlib, hashlib, zipfile, io,json,platform, math
import numpy as np,pandas as pd
D=pathlib.Path(__file__).resolve().parent;R=D.parent;P=D/'private';U=D/'public'
cfg=json.loads((D/'config.json').read_text()); checks=[]
def check(q,s):
 if not bool(q):raise AssertionError(s)
 checks.append(s)
def eq(a,b):return np.isclose(a,b,rtol=1e-9,atol=1e-7,equal_nan=True)
def close(a,b,s):check(np.all(eq(a,b)),s)
def H(b):return hashlib.sha256(b).hexdigest()
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
idx=pd.read_csv(R/cfg['catalog']); stages=['A02','A04','A05','A07','A08']
sel={s:idx[(idx.stage==s)&idx.archive_name.str.endswith('.zip')].iloc[0] for s in stages}
arc={}; manifests=[]
for s,a in sel.items():
 b=(R/a.local_prior_readback).read_bytes();check(H(b)==a.sha256,s+' archive SHA equal catalog')
 arc[s]=zipfile.ZipFile(io.BytesIO(b));manifests.append({'stage':s,'archive':a.archive_name,'sha256':a.sha256,'members':[]})
def member(s,n):
 b=arc[s].read(n);next(m for m in manifests if m['stage']==s)['members'].append({'member':n,'sha256':H(b),'bytes':len(b)})
 return b
def csv(s,n):return pd.read_csv(io.BytesIO(member(s,n)))
u=csv('A05','evaluation_units_PRIVATE.csv');v=csv('A05','evaluation_values_PRIVATE.csv');review=csv('A05','review_samples_PRIVATE.csv')
# A02 rasters for private case display only, local copies verified against archive member. H27 raster verified against prior A03 input manifest below.
gismembers=[
 ('GIS_and_report/candidate_polygon_ids_GH50_GH75_PRIVATE.tif','private_eval_base_v01/candidate_polygon_ids_GH50_GH75_PRIVATE.tif'),
 ('GIS_and_report/candidate_landscape16_GH50_GH75_PRIVATE.tif','private_eval_base_v01/candidate_landscape16_GH50_GH75_PRIVATE.tif')]
gis=[]
for n,path in gismembers:
 b=member('A02',n);h=H(b);check(H((R/path).read_bytes())==h,'A02 exact GIS member '+n)
 gis.append(dict(path=path,sha256=h,source='A02 ZIP member '+n))
a03m=json.loads((R/'ES-M02-A03_productivity_v0.1/INPUT_MANIFEST.json').read_text())
for role,path in [('landuse','private_pr_inputs/GeoAI Platform/C11_H27_LandUse_Reference10m(1).tif'),('legend','ES-M02-A03_productivity_v0.1/inputs/H27_display_legend.md')]:
 h=H((R/path).read_bytes());check(h==a03m['inputs'][role]['sha256'],'H27 '+role+' registered SHA')
 gis.append(dict(path=path,sha256=h,source='A03 INPUT_MANIFEST '+role))
base_metrics=['EC01_mean','EC01_stock','EC02_5','PR01_Forest2024','PR02_Paddy2015','PR03_FieldLegacy','PR04_GH_standard','PR05_CommerceLegacy','PR06_IndustryLegacy','EN01','EN02_NID','EN04_electric_median','EN04_CO2']
profiles=[];dist=[];cases=[]
for series in cfg['series']:
 x=u[u.series==series].copy();x.class_code=x.class_code.astype(int);x.unit_id=x.unit_id.astype(int);x=x.set_index('unit_id')
 check(len(x) in (7255,7264) and not x.index.duplicated().any(),series+' unique unit count');close(x.area_m2.sum(),16724500,series+' area conservation')
 vv=v[v.series==series].copy();check(not vv.duplicated(['unit_id','metric_key']).any(),series+' A05 unique metric join')
 for k in base_metrics:
  a=vv[vv.metric_key==k].set_index('unit_id');check(set(a.index)==set(x.index),series+' full '+k+' join')
  for field in ['value','eligible_quantity','covered_quantity','coverage_ratio','status']:
   x[k+'__'+field]=a[field].reindex(x.index)
 for k,n in [('EC01_mean','price_raw_m2'),('EN01','carbon_tC_per_land_ha'),('EN02_NID','forest_absorption_t_per_land_ha'),('PR04_GH_standard','GH_output_JPY_per_land_ha')]:
  raw=x[k+'__value'];x[n]=raw if k=='EC01_mean' else raw/(x.area_m2/1e4)*(-1 if k=='EN02_NID' else 1)
 # Use A04 existing exact forest/paddy/GFA measures, not recomputation from raster.
 e=csv('A04','GIS_and_report/'+series+'_EN_PRIVATE.csv').set_index('unit_id')
 check(not e.index.duplicated().any() and set(e.index)==set(x.index),series+' A04 ID join')
 close(e['class'].reindex(x.index),x.class_code,series+' A04 class key')
 close(e.forest_m2.reindex(x.index),x.EN02_NID__eligible_quantity.fillna(0),series+' forest eligible basis')
 close((e.forest_m2+e.paddy_m2).reindex(x.index),x.EN01__eligible_quantity.fillna(0),series+' forest/paddy carbon basis')
 close(e.GFA_numeric_conditional_m2.reindex(x.index),x.EN04_electric_median__covered_quantity.fillna(0),series+' GFA supported basis')
 for col in ['forest_m2','paddy_m2','GFA_all_m2','GFA_crosswalk_candidate_m2','GFA_numeric_conditional_m2']:
  x[col]=e[col].reindex(x.index)
 x['forest_share']=x.forest_m2/x.area_m2;x['paddy_share']=x.paddy_m2/x.area_m2
 x['field_legacy_share']=x.PR03_FieldLegacy__eligible_quantity/x.area_m2
 x['GH_AB_share']=x.PR04_GH_standard__eligible_quantity/x.area_m2
 x['GFA_eligible_per_land_m2']=x.EN04_electric_median__eligible_quantity/x.area_m2
 x['GFA_support_ratio']=x.EN04_electric_median__coverage_ratio
 # A07 sparse records, prove absent row is structural no estimated eligible function in A05.
 a=csv('A07',series+'_PR0506_PRIVATE.csv')
 for ind,key,legacy in [('PR-05','commerce','PR05_CommerceLegacy'),('PR-06','industry','PR06_IndustryLegacy')]:
  aa=a[a.indicator==ind].set_index('unit_id')
  check(not aa.index.duplicated().any() and set(aa.index)<=set(x.index),series+' A07 '+ind+' ID subset')
  close(aa.landscape_code,x.class_code.reindex(aa.index),series+' A07 '+ind+' class')
  eligible=aa.eligible_m2.reindex(x.index).fillna(0)
  close(eligible,x[legacy+'__eligible_quantity'].fillna(0),series+' A07 '+ind+' same eligible area; missing structural')
  x[key+'_eligible_m2']=eligible;x[key+'_share']=eligible/x.area_m2
  x[key+'_covered_m2']=aa.coefficient_covered_m2.reindex(x.index).fillna(0)
  x[key+'_value_JPY']=aa.conditional_JPY_year.reindex(x.index)
  x[key+'_value_per_eligible_m2']=x[key+'_value_JPY']/x[key+'_covered_m2'].replace(0,np.nan)
  x[key+'_value_per_land_ha']=x[key+'_value_JPY']/(x.area_m2/1e4)
 # A08 all unit ID, class, stored values. No household relocation.
 b=csv('A08',series+'_EN_increment_PRIVATE.csv').set_index('unit_id')
 check(not b.index.duplicated().any() and set(b.index)==set(x.index),series+' A08 full ID')
 close(b['class'].reindex(x.index),x.class_code,series+' A08 class')
 close(b.EN04_eligible_conditional_GFA_m2.reindex(x.index),x.GFA_numeric_conditional_m2,series+' A08 conditional GFA')
 x['allocated_households']=b.EN03_main_households_2015_area_weighted.reindex(x.index)
 x['allocated_households_per_land_ha']=x.allocated_households/(x.area_m2/1e4)
 x['household_CO2_t_year']=b.EN03_CO2_t_year_2023_factor.reindex(x.index)
 x['electric_CO2_supported_t_year']=b.EN04_electric_CO2_median_t_year_FY2015_supplier_scenario.reindex(x.index)
 x['electric_CO2_supported_t_per_land_ha']=x.electric_CO2_supported_t_year/(x.area_m2/1e4)
 x['official_share']=x.official_area_m2/x.area_m2
 x['representative_prior_review']=x.index.isin(review[review.series==series].unit_id.astype(int))
 check(x.class_code.nunique()==16,series+' 16 classes')
 profiles.append(x.reset_index())
 def quant(y,w,prob):
  good=np.isfinite(y)&np.isfinite(w)&(w>0)
  if not good.any():return np.nan
  val=np.asarray(y[good]);wt=np.asarray(w[good]);i=np.argsort(val,kind='stable')
  return float(val[i][np.searchsorted(np.cumsum(wt[i]),prob*wt.sum(),side='left')])
 cols=['price_raw_m2','official_share','distance_mean_m','forest_share','paddy_share','field_legacy_share','GH_AB_share','commerce_share','industry_share','carbon_tC_per_land_ha','forest_absorption_t_per_land_ha','commerce_value_per_land_ha','industry_value_per_land_ha','GFA_support_ratio','allocated_households_per_land_ha','electric_CO2_supported_t_per_land_ha']
 for code,g in x.groupby('class_code'):
  for col in cols:
   d=g[col]; w=g.area_m2; numeric=d.notna();d=d.astype(float)
   dist.append(dict(series=series,class_code=int(code),label=g.label.iloc[0],metric=col,polygon_count=len(g),class_area_ha=w.sum()/1e4,numeric_polygons=int(numeric.sum()),numeric_land_share=w[numeric].sum()/w.sum(),weighted_p10=quant(d,w,.10),weighted_p50=quant(d,w,.50),weighted_p90=quant(d,w,.90)))
 if series!=cfg['case_series']:continue
 def choose_pair(g,metric,price=False):
  cutoff=g.area_m2.quantile(.75)
  pool=g[g.area_m2>=cutoff].copy()
  if price:pool=pool[np.isclose(pool.official_share,1,rtol=0,atol=1e-12)]
  pool=pool[pool[metric].notna()].sort_index()
  ids=pool.index.to_numpy();a=pool.area_m2.to_numpy();v=pool[metric].to_numpy()
  # Pairing over the prefiltered upper-area quartile; deterministic candidate choice, not acceptance threshold.
  if len(pool)<2:return None,cutoff,len(pool)
  ratio=np.maximum(a[:,None],a[None,:])/np.minimum(a[:,None],a[None,:])
  delta=v[:,None]-v[None,:]
  ii,jj=np.where((ratio<=2)&(delta>1e-12))
  if not len(ii):return None,cutoff,len(pool)
  rank=np.lexsort((ids[jj],ids[ii],ratio[ii,jj],-delta[ii,jj]))
  i,j=ii[rank[0]],jj[rank[0]]
  return (int(ids[i]),int(ids[j])),float(cutoff),len(pool)
 for code,g in x.groupby('class_code'):
  metric=cfg['primary_driver_by_class'][str(code)]
  pair,cutoff,n=choose_pair(g,metric)
  if pair is None:
   cases.append(dict(pair_id=f'F{code}',class_code=int(code),class_label=g.label.iloc[0],selection='NO_MATCH',driver=metric,area_cutoff_m2=cutoff,pool_count=n));continue
  hi,lo=pair
  cases.append(dict(pair_id=f'F{code}',class_code=int(code),class_label=g.label.iloc[0],selection='DIAGNOSTIC_MATCHED_AREA',driver=metric,area_cutoff_m2=cutoff,pool_count=n,high_pid=hi,low_pid=lo,high_value=x.loc[hi,metric],low_value=x.loc[lo,metric],high_area_m2=x.loc[hi,'area_m2'],low_area_m2=x.loc[lo,'area_m2'],area_ratio=max(x.loc[hi,'area_m2'],x.loc[lo,'area_m2'])/min(x.loc[hi,'area_m2'],x.loc[lo,'area_m2'])))
 for code in [21,92]:
  g=x[x.class_code==code];metric='price_raw_m2';pair,cutoff,n=choose_pair(g,metric,True)
  if pair is None:
   cases.append(dict(pair_id=f'P{code}',class_code=int(code),class_label=g.label.iloc[0],selection='NO_MATCH',driver=metric,area_cutoff_m2=cutoff,pool_count=n));continue
  hi,lo=pair;cases.append(dict(pair_id=f'P{code}',class_code=int(code),class_label=g.label.iloc[0],selection='DIAGNOSTIC_MATCHED_AREA_FULL_OFFICIAL_SUPPORT',driver=metric,area_cutoff_m2=cutoff,pool_count=n,high_pid=hi,low_pid=lo,high_value=x.loc[hi,metric],low_value=x.loc[lo,metric],high_area_m2=x.loc[hi,'area_m2'],low_area_m2=x.loc[lo,'area_m2'],area_ratio=max(x.loc[hi,'area_m2'],x.loc[lo,'area_m2'])/min(x.loc[hi,'area_m2'],x.loc[lo,'area_m2'])))
out=pd.concat(profiles,ignore_index=True);dd=pd.DataFrame(dist);cc=pd.DataFrame(cases);found=cc[cc.selection!='NO_MATCH'];check(len(out)==14519,'14519 existing polygon profiles both independent series');check(len(dd)==512,'32 class series ×16 distribution measures');check(len(cc)==18,'predeclared 18 case-pair slots');check((found.area_ratio<=2).all(),'all selected diagnostic pairs matched area ratio <=2');check((found.high_value>found.low_value).all(),'all pair contrasts positive')
# Case data and future review plan: no claims of independent validation. 
details=[]
for r in found.to_dict('records'):
 for side in ['high','low']:
  a=out[(out.series==cfg['case_series'])&(out.unit_id==r[side+'_pid'])].iloc[0]
  details.append(dict(pair_id=r['pair_id'],side=side,driver=r['driver'],**a.to_dict()))
pd.DataFrame(details).to_csv(P/'PAIR_CASES_PRIVATE.csv',index=False);cc.to_csv(P/'PAIR_SELECTION_PRIVATE.csv',index=False)
out.to_csv(P/'POLYGON_PROFILES_PRIVATE.csv',index=False)
dd.to_csv(P/'WITHIN_CLASS_DISTRIBUTIONS_PRIVATE.csv',index=False)
# Only count and validation metadata public; exact polygon IDs/locations and numbers private.
for s,a in sel.items():check(H((R/a.local_prior_readback).read_bytes())==a.sha256,s+' unchanged after read-only analysis')
for a in gis:check(H((R/a['path']).read_bytes())==a['sha256'],'display source unchanged '+a['source'])
dump(U/'INPUT_MANIFEST.json',{'base_commit':cfg['base_commit'],'archive_members':manifests,'GIS_display_sources':gis,'no_125m_data_processing':True})
dump(U/'VALIDATION.json',{'checks':checks,'check_count':len(checks),'polygon_rows':len(out),'distribution_rows':len(dd),'pair_slots':len(cc),'matched_diagnostic_pairs':len(found),'prior_review_units_reused_as_tags':True,'no_existing_result_recomputed':True,'scientific_approval':False})
dump(U/'ENVIRONMENT.json',{'python':platform.python_version(),'numpy':np.__version__,'pandas':pd.__version__})
print('PASS',len(checks),'checks, polygon rows',len(out),'distribution rows',len(dd),'matched diagnostic pairs',len(found))
print(cc.to_string(index=False))
