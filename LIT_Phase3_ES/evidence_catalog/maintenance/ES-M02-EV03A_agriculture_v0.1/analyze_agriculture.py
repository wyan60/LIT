from pathlib import Path
import json,hashlib,zipfile,io
import numpy as np,pandas as pd
D=Path(__file__).resolve().parent; R=D.parent; P=D/'private';U=D/'public'; C=json.loads((D/'config.json').read_text())
checks=[];man=[]
def ck(b,msg):assert b,msg;checks.append(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def read(stage,name):
 folder=R/('ES-M02-EV02_within_class_contrasts_v0.1' if stage=='EV02' else 'ES-M02-EV03_tradeoffs_v0.1')
 m=json.loads((folder/'public/RUN_MANIFEST.json').read_text());zname=next(k for k in m['private_artifacts'] if k.endswith('.zip'));zpath=folder/'delivery'/zname; raw=zpath.read_bytes()
 ck(sha(raw)==m['private_artifacts'][zname]['sha256'],stage+' archive SHA')
 with zipfile.ZipFile(zpath) as z:
  b=z.read('private/'+name);ck(b==(folder/'private'/name).read_bytes(),name+' member local exact')
 man.append({'stage':stage,'archive':zname,'archive_sha256':sha(raw),'member':'private/'+name,'sha256':sha(b),'bytes':len(b)})
 return pd.read_csv(io.BytesIO(b))
p=read('EV02','POLYGON_PROFILES_PRIVATE.csv');c=read('EV03','CLASS_COMPARISON_PRIVATE.csv');rr=read('EV03','ASSOCIATIONS_PRIVATE.csv');decomp=read('EV03','FUNCTION_DECOMPOSITION_PRIVATE.csv')
metric={'paddy':'paddy_output','field_legacy':'field_legacy','GH':'GH_output'}
def wrank(v,w):
 t=pd.DataFrame({'v':np.asarray(v),'w':np.asarray(w)});g=t.groupby('v').w.sum(); return t.v.map((g.cumsum()-.5*g)/g.sum()).to_numpy()
def rho(x,y,w):
 if len(x)<2 or len(set(x))<2 or len(set(y))<2:return np.nan
 a=wrank(x,w);b=wrank(y,w);w=np.asarray(w);a=a-np.average(a,weights=w);b=b-np.average(b,weights=w)
 return float(np.sum(w*a*b)/np.sqrt(np.sum(w*a*a)*np.sum(w*b*b)))
def qr(v,w,t):
 v=np.asarray(v);w=np.asarray(w);i=np.argsort(v,kind='stable');return float(v[i][np.searchsorted(np.cumsum(w[i]),t*w.sum(),side='left')])
summary=[];rel=[];pts=[];clrows=[]
for ser in C['series']:
 g=p[p.series==ser].copy();cc=c[c.series==ser].copy()
 ck(len(g) in (7255,7264) and not g.unit_id.duplicated().any(),ser+' polygon ids and count')
 for k,pk in C['functions'].items():
  e=g[pk+'__eligible_quantity'];co=g[pk+'__covered_quantity'];v=g[pk+'__value'];gk=g[['unit_id','class_code','label','area_m2','price_raw_m2','official_share']].copy()
  gk['eligible']=e;gk['covered']=co;gk['value']=v
  gk['rate']=v/co.replace(0,np.nan)
  gk['share']=e/g.area_m2
  gk['land_density']=v/g.area_m2*1e4
  gk['known_contribution']=gk.land_density.mask((e==0)&v.isna(),0)
  gk['full']=np.isclose(e,co,atol=1e-8,rtol=1e-8)&(e>0)&v.notna()
  gk['official']=np.isclose(g.official_share,1,atol=1e-10,rtol=0)
  ck((co<=e+1e-5).all() and (e>=0).all(),ser+' '+k+' eligible/covered valid')
  dg=decomp[(decomp.series==ser)&(decomp.metric==metric[k])].sort_values('class_code')
  gg=gk.groupby('class_code').agg(eligible=('eligible','sum'),covered=('covered','sum'),v=('value','sum')).reindex(dg.class_code)
  ck(np.allclose(gg.eligible,dg.eligible_m2,rtol=1e-8,atol=1e-5) and np.allclose(gg.covered,dg.covered_m2,rtol=1e-8,atol=1e-5),ser+' '+k+' class basis EV03 match')
  ck(np.allclose(gg.v,cc.set_index('class_code').reindex(dg.class_code)[metric[k]].fillna(0)*cc.set_index('class_code').reindex(dg.class_code).area_ha,rtol=1e-8,atol=1e-4),ser+' '+k+' class contribution EV03 match')
  for mode,mask,weight in [('eligible_context_all',e>0,'eligible'),('eligible_context_official',(e>0)&gk.official,'eligible'),('covered_context_all',(co>0)&v.notna(),'covered'),('full_positive_all',gk.full,'eligible'),('full_positive_official',gk.full&gk.official,'eligible')]:
   z=gk[mask];w=z[weight];pr=z.price_raw_m2
   summary.append(dict(series=ser,function=k,scope=mode,n=len(z),weight_m2=w.sum(),fraction_total_eligible=w.sum()/e.sum(),price_mean=np.average(pr,weights=w),price_p10=qr(pr,w,.1),price_median=qr(pr,w,.5),price_p90=qr(pr,w,.9),rate=np.average(z.rate.dropna(),weights=z.loc[z.rate.notna(),'covered']) if z.rate.notna().any() else np.nan))
   if mode.startswith('full_positive'):
    rounded=z.rate.round(8)
    for key,y in [('rate',rounded),('eligible_share',z.share),('land_density',z.land_density)]:
     rel.append(dict(series=ser,function=k,scope=mode,measure=key,rho=rho(pr,y,w),n=len(z),weight_m2=w.sum(),rate_unique=int(rounded.nunique())))
  # Archived core class/polygon associations, no recalculation
  if k!='field_legacy':
   q=rr[(rr.series==ser)&(rr.x=='price')&(rr.y==metric[k])]
   ck(len(q)==6,ser+' '+k+' archived associations reused')
   for r in q.itertuples():rel.append(dict(series=ser,function=k,scope=r.scope,measure='land_density',rho=r.rho,n=r.n,weight_m2=r.weight_sum if 'polygon' in r.scope else np.nan,rate_unique=np.nan))
  else:
   # This reflects only estimated field contribution at the class level.
   ck(cc.field_legacy_coverage.between(0,1).all(),ser+' field partial coverage preserved')
   rel.append(dict(series=ser,function=k,scope='class_equal_partial_contribution',measure='land_density',rho=rho(cc.price,cc.field_legacy,np.ones(len(cc))),n=len(cc),weight_m2=np.nan,rate_unique=1))
   for scope,mask in [('polygon_known_partial_contribution',gk.known_contribution.notna()),('polygon_known_partial_official',gk.known_contribution.notna()&gk.official)]:
    z=gk[mask];rel.append(dict(series=ser,function=k,scope=scope,measure='land_density',rho=rho(z.price_raw_m2,z.known_contribution,z.area_m2),n=len(z),weight_m2=z.area_m2.sum(),rate_unique=1))
  for r in dg.itertuples():
   cl=cc[cc.class_code==r.class_code].iloc[0]
   clrows.append(dict(series=ser,function=k,class_code=r.class_code,label=cl.label,price=cl.price,land_value=r.value_per_land_ha,eligible_share=r.eligible_share,covered_share=r.covered_share,coverage=r.coverage,rate=r.effective_value_per_covered_m2))
  gk['series']=ser;gk['function']=k;pts.append(gk[gk.eligible>0])
  ck(np.isclose(co.sum()/e.sum(),1) if k!='field_legacy' else co.sum()/e.sum()<1,ser+' '+k+' coverage scope')
S=pd.DataFrame(summary);Rr=pd.DataFrame(rel);Cl=pd.DataFrame(clrows); Q=pd.concat(pts)
S.to_csv(P/'AGRICULTURE_CONTEXT_PRICE_PRIVATE.csv',index=False);Rr.to_csv(P/'AGRICULTURE_RELATIONS_PRIVATE.csv',index=False);Cl.to_csv(P/'AGRICULTURE_CLASS_PROFILES_PRIVATE.csv',index=False);Q.to_csv(P/'AGRICULTURE_POSITIVE_TARGET_POLYGONS_PRIVATE.csv',index=False)
ck(len(S)==30 and len(Cl)==96,'table dimensions')
ck(Rr[(Rr.measure=='rate')&(Rr.function.isin(['field_legacy','GH']))].rho.isna().all(),'constant coefficients rank correlation undefined')
ck(Rr.rho.dropna().abs().le(1+1e-12).all(),'rank correlation bounds')
for item in man:
 folder=Path(D.parent)/('ES-M02-EV02_within_class_contrasts_v0.1' if item['stage']=='EV02' else 'ES-M02-EV03_tradeoffs_v0.1')
 ck(sha((folder/'delivery'/item['archive']).read_bytes())==item['archive_sha256'],'input unchanged '+item['member'])
(U/'INPUT_MANIFEST.json').write_text(json.dumps({'base_commit':C['base_commit'],'inputs':man},indent=2));(U/'VALIDATION.json').write_text(json.dumps({'checks':checks,'check_count':len(checks),'context_rows':len(S),'association_rows':len(Rr),'class_rows':len(Cl),'positive_target_rows':len(Q),'scientific_approval':False,'no_upstream_recalc':True},indent=2))
print('PASS',len(checks),'checks; rows',len(S),len(Rr),len(Cl),len(Q))
print(S[S.series=='GH50_polygon'].round(3).to_string(index=False))
print(Rr[Rr.series=='GH50_polygon'].round(3).to_string(index=False))
