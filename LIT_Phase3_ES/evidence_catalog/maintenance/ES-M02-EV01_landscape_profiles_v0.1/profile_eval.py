import pandas as pd, numpy as np, pathlib, json, hashlib, zipfile, io, platform
D=pathlib.Path(__file__).resolve().parent; R=D.parent; P=D/'private'; U=D/'public'
cfg=json.loads((D/'config.json').read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
def write_json(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def check(q,m):
 if not bool(q):raise AssertionError(m)
 checks.append(m)
checks=[]; manifest=[]
source=pd.read_csv(R/cfg['catalog']); selected={s:source[(source.stage==s)&source.archive_name.str.endswith('.zip')].iloc[0] for s in ['A05','A06','A07','A08']}
archives={}
for stage,r in selected.items():
 path=R/r.local_prior_readback; b=path.read_bytes()
 check(sha(b)==r.sha256,stage+' archive registered SHA')
 archives[stage]=zipfile.ZipFile(io.BytesIO(b))
 manifest.append(dict(stage=stage,archive=r.archive_name,sha256=r.sha256,bytes=len(b),members=[]))
def read(stage,name):
 b=archives[stage].read(name);next(m for m in manifest if m['stage']==stage)['members'].append({'member':name,'sha256':sha(b),'bytes':len(b)})
 return pd.read_csv(io.BytesIO(b))
units=read('A05','evaluation_units_PRIVATE.csv'); profile=read('A06','profile_values_PRIVATE.csv'); pu=read('A06','profile_units_PRIVATE.csv')
totals=read('A05','parallel_totals_PRIVATE.csv')
av=read('A05','evaluation_values_PRIVATE.csv')
s07=read('A07','scenario_summary_PRIVATE.csv')
s08b=archives['A08'].read('SUMMARY_PRIVATE.json'); sm=json.loads(s08b);next(m for m in manifest if m['stage']=='A08')['members'].append(dict(member='SUMMARY_PRIVATE.json',sha256=sha(s08b),bytes=len(s08b)))
def eq(a,b):return np.isclose(a,b,rtol=1e-9,atol=1e-7,equal_nan=True)
def close(a,b,m):check(np.all(eq(a,b)),m)
def total(v):return v.sum(min_count=1)
def label_metric(key):return {'PR05_Municipal2015':'商業（市町別2015）','PR06_Municipal2015':'工業（市町別2015）','EN03_Households2015':'2015面積配分世帯','EN03_Spatial2023Factor':'家庭CO₂（面積配分）','EN04_SupportedGFA':'条件付き対象延床','EN04_ElectricCO2_Q1':'電力CO₂ Q1','EN04_ElectricCO2_median':'電力CO₂ 中央','EN04_ElectricCO2_Q3':'電力CO₂ Q3','PR03_NonfacilityResidual':'非施設畑作残差'}[key]
result=[];basis=[]
for series in cfg['comparison_series']:
 gh=series[:4]
 up=units[units.series==series].copy();up.class_code=up.class_code.astype(int);up.unit_id=up.unit_id.astype(int)
 c=pu[pu.series==series].copy(); c.profile_id=c.profile_id.astype(int)
 p=profile[profile.series==series].copy();p.profile_id=p.profile_id.astype(int)
 check(len(c)==16 and len(p)==432,series+' complete A06 16 × 27 profiles')
 check(not up.unit_id.duplicated().any(),series+' unit IDs unique')
 au=up.groupby('class_code').area_m2.sum()/1e4
 close(c.set_index('profile_id').area_ha.sort_index(),au.sort_index(),series+' class area vs A05 exact IDs')
 close(c.area_ha.sum(),1672.45,series+' ROI area conservation')
 for m in p.to_dict('records'):
  m['selection']='A06 baseline';m['origin_stage']='A06/A05';m['support_note']='A06 archived diagnostic; see source/status'
  if m['metric_key'] in ['PR05_CommerceLegacy','PR06_IndustryLegacy','EN03']:m['selection']='SUPERSEDED_LEGACY'
  if m['metric_key']=='PR03_FieldLegacy':m['selection']='REFERENCE_NONADDITIVE'
  if m['metric_key']=='EN04_CO2':m['selection']='HOLD'
  result.append(m)
 # A07 sparse eligible records, join with the identical enumerated polygon IDs. Check omitted units have zero original eligible area.
 a=read('A07',series+'_PR0506_PRIVATE.csv')
 check(not a.duplicated(['indicator','unit_id']).any(),series+' A07 unique per indicator and polygon')
 a=a.merge(up[['unit_id','class_code']],on='unit_id',how='left',validate='many_to_one')
 close(a.landscape_code,a.class_code,series+' A07 polygon class ID')
 b=read('A08',series+'_EN_increment_PRIVATE.csv')
 b=b.merge(up[['unit_id','class_code']],on='unit_id',how='outer',validate='one_to_one',indicator=True)
 check((b._merge=='both').all(),series+' A08 complete unit-ID join')
 close(b['class'],b.class_code,series+' A08 class ID')
 ecols=sm['labels']
 for j,key in enumerate(ecols):
  close(b[key].sum(),sm['totals'][j],series+' A08 sum '+key)
 a05v=av[av.series==series]
 def append(k,ind,uid,value,eligible,covered,den,unit,origin,selection,note):
  cc=c[c.profile_id==uid].iloc[0]; area=cc.area_ha
  result.append(dict(series=series,profile_id=uid,label=cc.label,area_ha=area,indicator=ind,metric_key=k,metric_label=label_metric(k),unit=unit,denominator=den,value=value,eligible_quantity=eligible,covered_quantity=covered,coverage_ratio=covered/eligible if eligible>0 else np.nan,diagnostic_value_per_land_ha=value/area if area>0 and pd.notna(value) else np.nan,value_per_covered_quantity=value/covered if covered>0 and pd.notna(value) else np.nan,numeric_units=np.nan,null_units=np.nan,input_status_counts='',scientific_approval='NOT_APPROVED',source=origin,selection=selection,origin_stage=origin,support_note=note))
 for ind,legacy,new in [('PR-05','PR05_CommerceLegacy','PR05_Municipal2015'),('PR-06','PR06_IndustryLegacy','PR06_Municipal2015')]:
  aa=a[a.indicator==ind]
  old=a05v[a05v.metric_key==legacy][['unit_id','eligible_quantity']]
  jj=old.merge(aa[['unit_id','eligible_m2']],on='unit_id',how='outer',validate='one_to_one')
  close(jj.eligible_quantity.fillna(0),jj.eligible_m2.fillna(0),series+' A07 same eligible polygon areas '+ind)
  oldtot=s07[s07.indicator==ind].iloc[0]
  close(aa.conditional_JPY_year.sum(),oldtot.conditional_JPY_year,series+' A07 ROI total '+ind)
  for uid in c.profile_id:
   x=aa[aa.class_code==uid]; eligible=x.eligible_m2.sum(); covered=x.coefficient_covered_m2.sum()
   append(new,ind,uid,total(x.conditional_JPY_year),eligible,covered,'eligible_function_area_m2','JPY/year','A07','CURRENT_DIAGNOSTIC','Municipal 2015 sales or shipments proxy, not value added; full eligible coefficient support not accuracy.')
 for uid in c.profile_id:
  x=b[b.class_code==uid]
  hh=x[ecols[0]].sum(); gfa=x[ecols[2]].sum()
  old=p[(p.profile_id==uid)&(p.metric_key=='EN04_electric_median')].iloc[0]; el=old.eligible_quantity
  close(gfa,old.covered_quantity,series+' A08 supported GFA class '+str(uid))
  append('EN03_Households2015','EN-03',uid,hh,hh,hh,'allocated_household','households','A08','AUXILIARY','Equal density across census block, not observed household points or occupancy in specific class.')
  append('EN03_Spatial2023Factor','EN-03',uid,total(x[ecols[1]]),hh,hh,'allocated_household','t-CO2/year','A08','CURRENT_DIAGNOSTIC','2015 uniform area allocation × 2023 factor; not class-specific observed emissions.')
  append('EN04_SupportedGFA','EN-04',uid,gfa,el,gfa,'nonpure_res_excluded_GFA_m2','m²','A08','AUXILIARY','Actual conditional coefficient support only.')
  for j,metric in enumerate(['Q1','median','Q3'],3):
   append('EN04_ElectricCO2_'+metric,'EN-04',uid,total(x[ecols[j]]),el,gfa,'nonpure_res_excluded_GFA_m2','t-CO2/year','A08','CURRENT_DIAGNOSTIC' if j==4 else 'SENSITIVITY','Electricity-only scenario; not all fuel, not total burden.')
  append('PR03_NonfacilityResidual','PR-03',uid,np.nan,np.nan,np.nan,'nonfacility area unverified','JPY/year','A08','HOLD','No nonfacility residual; prior legacy not additive with GH.')
 # Separate structural area/intensity drivers, no sum of different functional areas.
 for uid in c.profile_id:
  z=p[p.profile_id==uid].set_index('metric_key');area=float(c[c.profile_id==uid].area_m2.iloc[0])
  basis.append(dict(series=series,class_code=uid,label=c[c.profile_id==uid].label.iloc[0],area_ha=area/1e4,official_road_price_area_share=c[c.profile_id==uid].official_area_share.iloc[0],mean_road_distance_m=c[c.profile_id==uid].road_mean_distance_m.iloc[0],
    forest_share=z.loc['EN02_NID','eligible_quantity']/area,paddy_share=(z.loc['EN01','eligible_quantity']-z.loc['EN02_NID','eligible_quantity'])/area,
    field_legacy_area_share=z.loc['PR03_FieldLegacy','eligible_quantity']/area,GH_AB_footprint_share=z.loc['PR04_GH_standard','eligible_quantity']/area,
    commerce_area_share=z.loc['PR05_CommerceLegacy','eligible_quantity']/area,industry_area_share=z.loc['PR06_IndustryLegacy','eligible_quantity']/area,
    GFA_eligible_per_land_m2=z.loc['EN04_electric_median','eligible_quantity']/area,GFA_support_rate=z.loc['EN04_electric_median','coverage_ratio']))
res=pd.DataFrame(result); struct=pd.DataFrame(basis)
check(len(res)==1152,'2 × 16 × 36 scenario rows')
check(not res.duplicated(['series','profile_id','metric_key']).any(),'unique class-metric key')
for series in cfg['comparison_series']:
 for metric in ['EC01_stock','PR01_Forest2024','PR02_Paddy2015','PR04_GH_standard','EN01','EN02_NID','EN04_electric_median']:
  x=res[(res.series==series)&(res.metric_key==metric)].value.sum(min_count=1); y=totals[(totals.series==series)&(totals.metric_key==metric)].value.iloc[0]
  close(x,y,series+' A06 source conservation '+metric)
for m in manifest:
 r=selected[m['stage']];check(sha((R/r.local_prior_readback).read_bytes())==r.sha256,m['stage']+' source file unchanged')
res.to_csv(P/'CLASS_METRICS_PRIVATE.csv',index=False)
struct.to_csv(P/'FUNCTION_BASIS_PRIVATE.csv',index=False)
# Derived comparison, absolute and relative differences kept alongside both candidates; no new thresholds.
sub=res[res.metric_key.isin(cfg['source_metrics'])]
cols=['series','profile_id','label','metric_key','unit','value','area_ha','diagnostic_value_per_land_ha','coverage_ratio','eligible_quantity','covered_quantity']
q=sub[cols].copy();a=q[q.series=='GH50_polygon'].drop(columns='series');b=q[q.series=='GH75_polygon'].drop(columns='series');diff=a.merge(b,on=['profile_id','label','metric_key','unit'],suffixes=('_GH50','_GH75'),validate='one_to_one')
for k in ['value','area_ha','diagnostic_value_per_land_ha','coverage_ratio']:
 diff[k+'_delta']=diff[k+'_GH75']-diff[k+'_GH50']
diff.to_csv(P/'CLASS_SENSITIVITY_PRIVATE.csv',index=False)
# Exploratory display matrix for human interpretation only.
base=res[res.series=='GH50_polygon']
den=base.pivot(index='profile_id',columns='metric_key',values='diagnostic_value_per_land_ha')
values=base.pivot(index='profile_id',columns='metric_key',values='value')
struct50=struct[struct.series=='GH50_polygon'].set_index('class_code')
summary=pd.DataFrame({'label':struct50.label,'area_ha':struct50.area_ha,'price_proxy_raw_m2':values.EC01_mean,'carbon_tC_ha':den.EN01,'absorption_tCO2_ha_year':-den.EN02_NID,'forest_income_JPY_ha_year':den.PR01_Forest2024,'paddy_JPY_ha_year':den.PR02_Paddy2015,'field_legacy_JPY_ha_year':den.PR03_FieldLegacy,'GH_JPY_ha_year':den.PR04_GH_standard,'commerce_JPY_ha_year':den.PR05_Municipal2015,'industry_JPY_ha_year':den.PR06_Municipal2015,'households_alloc_ha':den.EN03_Households2015,'electric_CO2_supported_t_ha_year':den.EN04_ElectricCO2_median,'EN04_coverage':struct50.GFA_support_rate,'forest_share':struct50.forest_share,'paddy_share':struct50.paddy_share,'GH_AB_footprint_share':struct50.GH_AB_footprint_share,'commerce_share':struct50.commerce_area_share,'industry_share':struct50.industry_area_share,'road_official_area_share':struct50.official_road_price_area_share,'road_distance_m':struct50.mean_road_distance_m})
summary.to_csv(P/'GH50_PROFILE_PRIVATE.csv',index_label='class_code')
write_json(U/'INPUT_MANIFEST.json',{'catalog':cfg['catalog'].split('/')[0],'base_commit':cfg['base_commit'],'archive_members':manifest,'unchanged':True})
write_json(U/'VALIDATION.json',{'checks':checks,'check_count':len(checks),'class_metric_rows':len(res),'class_series':2,'classes_each':16,'upstream_recomputed':False,'scientific_approval':False,'interpretation_only':True})
write_json(U/'ENVIRONMENT.json',{'python':platform.python_version(),'pandas':pd.__version__,'numpy':np.__version__})
print('PASS checks',len(checks),'rows',len(res))
print(summary.round(3).to_string())
