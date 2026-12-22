from pathlib import Path
import hashlib,json,zipfile,itertools,io
import numpy as np,pandas as pd
D=Path(__file__).resolve().parent;R=D.parent;P=D/'private';U=D/'public';C=json.loads((D/'config.json').read_text())
checks=[]; manifest=[]
def ck(b,msg):
 assert b,msg
 checks.append(msg)
def close(a,b,msg,atol=1e-5):
 ck(np.allclose(a,b,rtol=1e-8,atol=atol,equal_nan=True),msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def load(stage,filename,member):
 src=R/('ES-M02-EV01_landscape_profiles_v0.1' if stage=='EV01' else 'ES-M02-EV02_within_class_contrasts_v0.1')
 reg=json.loads((src/'public/RUN_MANIFEST.json').read_text())
 path=src/'delivery'/filename
 orig=path.read_bytes(); ck(sha(orig)==reg['private_artifacts'][filename]['sha256'],stage+' archive registered SHA')
 with zipfile.ZipFile(path) as z:
  name=next(n for n in z.namelist() if n.endswith('/'+member) or n==member)
  b=z.read(name); ck(b==(src/'private'/member).read_bytes(),stage+' member local identical '+member)
 manifest.append(dict(stage=stage,archive=filename,archive_sha256=sha(orig),member=name,member_sha256=sha(b),bytes=len(b)))
 return pd.read_csv(io.BytesIO(b))
a='ES-M02-EV01_PRIVATE_landscape_profiles_v0.1.zip'; b='ES-M02-EV02_PRIVATE_within_class_contrasts_v0.1.zip'
m=load('EV01',a,'CLASS_METRICS_PRIVATE.csv'); f=load('EV01',a,'FUNCTION_BASIS_PRIVATE.csv')
p=load('EV02',b,'POLYGON_PROFILES_PRIVATE.csv'); pairs=load('EV02',b,'PAIR_SELECTION_PRIVATE.csv')
mkeys={'price':'EC01_mean','forest_income':'PR01_Forest2024','paddy_output':'PR02_Paddy2015','GH_output':'PR04_GH_standard','commerce':'PR05_Municipal2015','industry':'PR06_Municipal2015','carbon':'EN01','uptake':'EN02_NID','field_legacy':'PR03_FieldLegacy','household_CO2':'EN03_Spatial2023Factor','electric_CO2':'EN04_ElectricCO2_median','rent_5pct':'EC02_5'}
pkeys={'price':'EC01_mean','forest_income':'PR01_Forest2024','paddy_output':'PR02_Paddy2015','GH_output':'PR04_GH_standard','carbon':'EN01','uptake':'EN02_NID','field_legacy':'PR03_FieldLegacy','rent_5pct':'EC02_5'}
core=C['core']; secondary=C['secondary']; rows=[]; allp=[]; cls=[]
for series in C['series']:
 mm=m[m.series==series]; ff=f[f.series==series].set_index('class_code'); pp=p[p.series==series].copy().set_index('unit_id')
 ck(not pp.index.duplicated().any() and pp.class_code.nunique()==16,series+' unique polygon IDs, 16')
 ck(not mm.duplicated(['profile_id','metric_key']).any(),series+' unique class keys')
 ck(len(ff)==16,series+' function basis classes')
 cl=ff[['label','area_ha','forest_share','paddy_share','field_legacy_area_share','GH_AB_footprint_share','commerce_area_share','industry_area_share','GFA_support_rate','official_road_price_area_share']].copy()
 close(pp.groupby('class_code').area_m2.sum().reindex(cl.index)/1e4,cl.area_ha,series+' class area closure')
 for k,metric in mkeys.items():
  x=mm[mm.metric_key==metric].set_index('profile_id').reindex(cl.index)
  z=x.value.copy(); e=x.eligible_quantity; cover=x.covered_quantity
  if k in pkeys:
   pk=pkeys[k]; pv=pp[pk+'__value'].copy(); pe=pp[pk+'__eligible_quantity']; pc=pp[pk+'__covered_quantity']
  elif k in ['commerce','industry']:
   pv=pp[k+'_value_JPY'].copy();pe=pp[k+'_eligible_m2'];pc=pp[k+'_covered_m2']
  elif k=='household_CO2':
   pv=pp.household_CO2_t_year.copy();pe=pp.allocated_households;pc=pe
  else:
   pv=pp.electric_CO2_supported_t_year.copy();pe=pp.EN04_electric_median__eligible_quantity;pc=pp.GFA_numeric_conditional_m2
  if k!='price':
   # No-target contribution is structural; missing positive eligible stays NA.
   ck(not ((pe==0)&pv.notna()&(pv.abs()>1e-10)).any(),series+' '+k+' zero target not positive')
   if k!='electric_CO2':
    pv=pv.mask((pe==0)&pv.isna(),0); z=z.mask((e==0)&z.isna(),0)
   sign=-1 if k=='uptake' else 1
   pp[k]=pv*sign/(pp.area_m2/1e4);cl[k]=z*sign/cl.area_ha
   if k!='electric_CO2':
    group=pv.groupby(pp.class_code).sum(min_count=1).reindex(cl.index)
    # partial field: all NA at positive target may still coexist with structural zeros; class totals use existing numeric contributions
    close(group,z,series+' '+k+' archived class/polygon aggregate',atol=1e-4)
   else:
    close(pv.groupby(pp.class_code).sum(min_count=1).reindex(cl.index),z,series+' electricity supported totals',atol=1e-4)
  else:
   pp[k]=pv;cl[k]=z
   close((pv*pp.area_m2).groupby(pp.class_code).sum().reindex(cl.index)/(cl.area_ha*1e4),z,series+' price area-weighted class')
  cl[k+'_coverage']=x.coverage_ratio
  pp[k+'_eligible']=pe; pp[k+'_covered']=pc
  if k in core:
   ck(pp[k].notna().all() and cl[k].notna().all(),series+' '+k+' complete accounted contribution')
   if k!='price':close(pc,pe,series+' '+k+' positive target full coverage')
  if k in ['forest_income','paddy_output','GH_output','commerce','industry','carbon','uptake','field_legacy']:
   for i in cl.index:
    val=z.loc[i]*(-1 if k=='uptake' else 1); h=cl.area_ha.loc[i]; el=e.loc[i]; co=cover.loc[i]
    intensity=val/co if co>0 and pd.notna(val) else np.nan
    recon=intensity*(co/(h*1e4))*1e4 if pd.notna(intensity) else (0 if el==0 else np.nan)
    if pd.notna(recon):close(recon,cl[k].loc[i],series+' decomposition '+k+' '+str(i))
    rows.append(dict(series=series,class_code=i,metric=k,eligible_m2=el,covered_m2=co,eligible_share=el/(h*1e4),covered_share=co/(h*1e4),effective_value_per_covered_m2=intensity,value_per_land_ha=cl[k].loc[i],coverage=x.coverage_ratio.loc[i]))
 # Hypothetical rent is deterministic price times assumed 5 percent.
 close(cl.rent_5pct,cl.price*1e4*.05,series+' EC02_5 deterministic, not independent')
 cl['series']=series;cl['class_code']=cl.index
 pp['series']=series;pp['unit_id']=pp.index
 cls.append(cl.reset_index(drop=True));allp.append(pp.reset_index(drop=True))
q=pd.concat(allp,ignore_index=True); c=pd.concat(cls,ignore_index=True)
decomp=pd.DataFrame(rows);decomp.to_csv(P/'FUNCTION_DECOMPOSITION_PRIVATE.csv',index=False)
c.to_csv(P/'CLASS_COMPARISON_PRIVATE.csv',index=False)
# Weighted ranks (mid-CDF, ties share midpoint); Pearson of rank variables.
def wrank(y,w):
 t=pd.DataFrame({'y':np.asarray(y),'w':np.asarray(w)}); g=t.groupby('y',sort=True).w.sum(); mid=(g.cumsum()-.5*g)/g.sum()
 return t.y.map(mid).to_numpy()
def cor(a,b,w):
 w=np.asarray(w);a=np.asarray(a);b=np.asarray(b)
 da=a-np.average(a,weights=w);db=b-np.average(b,weights=w)
 den=np.sqrt(np.sum(w*da*da)*np.sum(w*db*db))
 return np.sum(w*da*db)/den if den>0 else np.nan
def rankcor(d,x,y,wcol,within=False):
 d=d.dropna(subset=[x,y,wcol]);d=d[d[wcol]>0].copy()
 if within:
  aa=[];bb=[];ww=[]
  for code,g in d.groupby('class_code'):
   if len(g)<2:continue
   w=g[wcol].to_numpy(); a=wrank(g[x],w);b=wrank(g[y],w)
   aa.extend(a-np.average(a,weights=w));bb.extend(b-np.average(b,weights=w));ww.extend(w)
  return cor(aa,bb,ww),len(d),d[wcol].sum()
 w=d[wcol].to_numpy();return cor(wrank(d[x],w),wrank(d[y],w),w),len(d),d[wcol].sum()
results=[]
for series in C['series']:
 cc=c[c.series==series].copy();cc['ones']=1
 qq=q[q.series==series].copy()
 for x,y in itertools.combinations(core,2):
  for scope,dd,w,within in [('class_equal',cc,'ones',False),('class_area_weighted',cc,'area_ha',False),('polygon_pooled',qq,'area_m2',False),('polygon_within_class',qq,'area_m2',True)]:
   rho,n,total=rankcor(dd,x,y,w,within);results.append(dict(series=series,scope=scope,x=x,y=y,rho=rho,n=n,weight_sum=total,area_fraction=dd.area_m2.sum()/qq.area_m2.sum() if 'polygon' in scope else 1))
  if 'price' in [x,y]:
   official=qq[np.isclose(qq.official_share,1,atol=1e-10)]
   for scope,within in [('polygon_official_only',False),('polygon_official_within_class',True)]:
    rho,n,total=rankcor(official,x,y,'area_m2',within);results.append(dict(series=series,scope=scope,x=x,y=y,rho=rho,n=n,weight_sum=total,area_fraction=official.area_m2.sum()/qq.area_m2.sum()))
# secondary never conflated with whole functions: coverage and supporting population.
support=[]
for (s,i),g in q.groupby(['series','class_code']):
 for k in ['field_legacy','electric_CO2','household_CO2']:
  e=g[k+'_eligible'];v=g[k];co=g[k+'_covered']
  support.append(dict(series=s,class_code=i,metric=k,eligible=e.sum(),covered=co.sum(),coverage=co.sum()/e.sum() if e.sum()>0 else np.nan,populated_land_share=g.loc[v.notna() & (e>0),'area_m2'].sum()/g.area_m2.sum(),eligible_positive_missing=int(((e>0)&v.isna()).sum()),numeric_land_ha_value=float((v*g.area_m2/1e4).sum(min_count=1)/(g.area_m2.sum()/1e4))))
rr=pd.DataFrame(results); rr.to_csv(P/'ASSOCIATIONS_PRIVATE.csv',index=False); pd.DataFrame(support).to_csv(P/'SECONDARY_SUPPORT_PRIVATE.csv',index=False)
# Existing case contrasts on the eight account quantities; no new selection.
cp=[]
for _,pair in pairs.iterrows():
 for role in ['high','low']:
  pid=int(pair[role+'_pid']); x=q[(q.series=='GH50_polygon')&(q.unit_id==pid)]
  ck(len(x)==1,'pair '+pair.pair_id+' '+role+' exact key');z=x.iloc[0]
  cp.append(dict(pair_id=pair.pair_id,role=role,unit_id=pid,class_code=z.class_code,label=z.label,area_m2=z.area_m2,**{k:z[k] for k in core+secondary},forest_share=z.forest_share,paddy_share=z.paddy_share,field_legacy_share=z.field_legacy_share,commerce_share=z.commerce_share,industry_share=z.industry_share,GH_AB_share=z.GH_AB_share,official_share=z.official_share,GFA_support_ratio=z.GFA_support_ratio))
pd.DataFrame(cp).to_csv(P/'REUSED_CONTRASTS_PRIVATE.csv',index=False)
ck(len(rr)==2*(28*4+7*2),'association table dimensions')
ck((rr.rho.abs().dropna()<=1+1e-10).all(),'correlation bounds')
ck(len(c)==32 and len(q)==14519,'frozen class and polygon counts')
for x in manifest:
 root=R/('ES-M02-EV01_landscape_profiles_v0.1' if x['stage']=='EV01' else 'ES-M02-EV02_within_class_contrasts_v0.1')
 ck(sha((root/'delivery'/x['archive']).read_bytes())==x['archive_sha256'],'archive unchanged '+x['member'])
(U/'INPUT_MANIFEST.json').write_text(json.dumps({'inputs':manifest,'base_commit':C['base_commit']},indent=2))
(U/'VALIDATION.json').write_text(json.dumps({'checks':checks,'check_count':len(checks),'class_rows':len(c),'polygon_rows':len(q),'association_rows':len(rr),'decomposition_rows':len(decomp),'case_slots':len(cp),'scientific_approval':False,'no_upstream_recalculation':True,'no_125m':True},indent=2))
(U/'ENVIRONMENT.json').write_text(json.dumps({'numpy':np.__version__,'pandas':pd.__version__},indent=2))
print('PASS',len(checks),'checks',len(rr),'relationships',len(decomp),'decompositions',len(cp),'case roles')
for xx,yy in [('price','carbon'),('price','uptake'),('carbon','uptake'),('carbon','forest_income'),('paddy_output','carbon'),('GH_output','carbon'),('commerce','industry'),('commerce','carbon'),('industry','carbon'),('price','commerce'),('price','industry'),('price','GH_output')]:
 z=rr[(rr.series=='GH50_polygon')&(((rr.x==xx)&(rr.y==yy))|((rr.x==yy)&(rr.y==xx)))]
 print(xx,yy,'; '.join(f'{a.scope} {a.rho:.3f} n={a.n}' for a in z.itertuples()))
