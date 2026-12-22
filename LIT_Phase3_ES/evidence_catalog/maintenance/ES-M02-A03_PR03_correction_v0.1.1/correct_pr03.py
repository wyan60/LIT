"""Apply only previously decided K13-4 no-rededuction rule to PR03.
Preserve all A03 v0.1 results. Reuse H27 raster, municipality, A02 IDs.
"""
import csv,json,sys,hashlib,zipfile,html,base64
from pathlib import Path
import numpy as np
from osgeo import gdal
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
gdal.UseExceptions()
root=Path(sys.argv[1]); cfg=json.loads((root/'config.json').read_text());paths={k:Path(v) for k,v in cfg['inputs'].items()}
def info(p):return {'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'bytes':p.stat().st_size}
man={'stage':cfg['stage'],'version':cfg['version'],'config':info(root/'config.json'),'code':info(Path(__file__)),'inputs':{k:info(v) for k,v in paths.items()},'scope':'PR03 delta only; no regeneration','source':'ES-K13-4 施設農業生産性 シナリオ試算, 2026-12-21, no GH re-deduction; user correction 2026-12-22'}
(root/'INPUT_MANIFEST.json').open('x').write(json.dumps(man,ensure_ascii=False,indent=2)+'\n')
assert man['inputs']['previous_archive']['sha256']=='9bd84d53cdfe3933786039c64d23716878029594df2106abfd9b98250aaf3f4f'
with zipfile.ZipFile(paths['previous_archive']) as z:
 for k in ['municipality','original_summary']:
  assert z.read('GIS_and_report/'+paths[k].name)==paths[k].read_bytes()
d={k:gdal.Open(str(paths[k])) for k in ['landscape','zones','landuse','municipality','gh','pids','classes']}
ld=d['landscape'];gt=ld.GetGeoTransform();w,h=ld.RasterXSize,ld.RasterYSize
for x in d.values():assert (x.RasterXSize,x.RasterYSize,x.GetGeoTransform(),x.GetSpatialRef().GetAuthorityCode(None))==(w,h,gt,'32654')
fine=ld.GetRasterBand(3).ReadAsArray();valid=fine!=65535;assert int(valid.sum())==167245
lu=d['landuse'].ReadAsArray();city=d['municipality'].ReadAsArray();gh=d['gh'].GetRasterBand(2).ReadAsArray();zone=d['zones'].ReadAsArray()
pids=d['pids'].ReadAsArray();classes=d['classes'].ReadAsArray()
field=valid&np.isin(lu,cfg['codes']); fuj=field&(city==14205)
row=next(x for x in csv.DictReader(open(paths['baseline'],encoding='utf-8-sig')) if x['value_id']==cfg['coefficient_id'])
coef=float(row['value']);assert row['unit']=='JPY/m2/year'
old=next(x for x in csv.DictReader(open(paths['original_summary'],encoding='utf-8-sig')) if x['indicator']=='PR-03')
out=Path(cfg['output']);out.mkdir(exist_ok=False)
new_area=float(field.sum()*100);new_fuj=float(fuj.sum()*100);new_value=new_fuj*coef
assert np.isclose(new_area-float(old['eligible_m2']),gh[field].sum()) and np.isclose(new_fuj-float(old['covered_m2']),gh[fuj].sum())
def savecsv(fn,rs):
 with (out/fn).open('x',encoding='utf-8-sig',newline='') as f:
  wr=csv.DictWriter(f,fieldnames=list(rs[0]));wr.writeheader();wr.writerows(rs)
groupings={'Z03':zone[field,None],'Z03_class16':np.stack([zone[field],fine[field]],1),'class16':fine[field,None],'GH50_polygon':np.stack([pids[0][field],classes[0][field]],1),'GH75_polygon':np.stack([pids[1][field],classes[1][field]],1),'municipality_H27':city[field,None]}
counts={}
for nm,keys in groupings.items():
 uniq,inv=np.unique(keys,axis=0,return_inverse=True);inv=inv.ravel();total=np.bincount(inv)*100.;covered=np.bincount(inv,weights=100.*(city[field]==14205));prev=np.bincount(inv,weights=100.-gh[field]);val=covered*coef
 assert np.isclose(total.sum(),new_area) and np.isclose(covered.sum(),new_fuj) and np.isclose(val.sum(),new_value)
 rs=[{'scenario':'PR03_FieldLegacy','indicator':'PR-03','series':nm,'unit_id':int(k[0]),'landscape_code':int(k[1]) if len(k)>1 else '', 'eligible_m2':total[i],'coefficient_covered_m2':covered[i],'missing_coefficient_m2':total[i]-covered[i],'conditional_JPY_year':val[i] if covered[i]>0 else '', 'previous_eligible_m2':prev[i],'delta_m2':total[i]-prev[i],'status':'Fujisawa_legacy_nonadditive_numerator_HOLD'} for i,k in enumerate(uniq)]
 savecsv(nm+'_PR03_REPLACEMENT_PRIVATE.csv',rs);counts[nm]=len(rs)
# Replacement single pair of raster bands only, do not copy all original PR bands.
arr=np.where(valid,field.astype(float)*100,-9999.);v=np.where(fuj,100*coef,-9999.)
r=gdal.GetDriverByName('GTiff').Create(str(out/'PR03_replacement_PRIVATE.tif'),w,h,2,gdal.GDT_Float64,options=['COMPRESS=DEFLATE','TILED=YES'])
r.SetGeoTransform(gt);r.SetProjection(ld.GetProjection())
for i,(b,name) in enumerate([(arr,'PR-03_eligible_m2_no_GH_rededuction'),(v,'PR-03_legacy_conditional_JPY_year_Fujisawa_only')],1): rb=r.GetRasterBand(i);rb.SetNoDataValue(-9999.);rb.SetDescription(name);rb.WriteArray(b)
r.FlushCache();r=None
r=gdal.Open(str(out/'PR03_replacement_PRIVATE.tif'));assert np.array_equal(r.GetRasterBand(1).ReadAsArray(),arr) and np.array_equal(r.GetRasterBand(2).ReadAsArray(),v)
s={'old_area_m2':float(old['eligible_m2']),'corrected_area_m2':new_area,'old_Fujisawa_m2':float(old['covered_m2']),'corrected_Fujisawa_m2':new_fuj,'old_JPY_year':float(old['conditional_JPY_year']),'corrected_legacy_JPY_year':new_value,'delta_legacy_JPY_year':new_value-float(old['conditional_JPY_year']),'GH_overlap_m2_diagnostic':float(gh[field].sum()),'coefficient':coef,'coefficient_id':row['value_id'],'coverage_missing_m2':new_area-new_fuj,'six_paths_conservation':True,'replacement_raster_readback':True,'rows':counts,'other_indicators':'unchanged, not rerun','scientific_approval':False,'note':'No GH deduction for H27 field; legacy numerator may include greenhouse output; K13-4 residual formula designed but not a verified new PR03 coefficient.'}
(out/'SUMMARY_PRIVATE.json').write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')
plt.rcParams['font.family']='Noto Sans CJK JP'; fig,ax=plt.subplots(figsize=(8,3.5))
oldv=[s['old_area_m2']/1e4,s['old_Fujisawa_m2']/1e4];newv=[new_area/1e4,new_fuj/1e4]
y=np.arange(2);a=ax.barh(y-.18,oldv,.32,label='旧：GH再控除',color='#a2a8ac');b=ax.barh(y+.18,newv,.32,label='訂正：再控除なし',color='#20897f');ax.bar_label(a,fmt='%.2f',padding=3);ax.bar_label(b,fmt='%.2f',padding=3);ax.invert_yaxis();ax.set_yticks(y,['4市町ROI','藤沢ROI内']);ax.set_xlabel('ha');ax.set_xlim(0,540);ax.set_title('PR-03 H27露地畑面積の訂正');ax.legend(loc='lower right',frameon=False);ax.spines[['top','right']].set_visible(False);fig.tight_layout();fig.savefig(out/'PR03_area_correction_PRIVATE.png',dpi=150);plt.close(fig)
p='ES-K13-4（2026-12-21）はH27露地畑と農業施設用地を区別し、GH-A/Bを再控除しないと明記。v0.1では混合時点のGH-ABCを差し引いたため、この決定に反した。H27 10201/10202 の100㎡中心画素面積を復元し、GH重なりは時点・画素中心差の診断のみとした。PR03だけ差替え、その他指標とA01/A02不変。'
p2='分子は別の論点。旧原単位320.153061円/㎡/年は野菜産出額と旧畑面積の比で、施設分離された新原単位ではない。K13-4は市全域の野菜・花き産出額から対応する施設仮説売上のみを控除する設計済み。実測露地生産額・同年同範囲の確定係数は未登録のため旧値は感度としてのみ残しGH推計と合算しない。'
t=[['項目','v0.1','v0.1.1'],['4市町ROI面積 ha',f"{oldv[0]:.2f}",f"{newv[0]:.2f}"],['藤沢ROI面積 ha',f"{oldv[1]:.2f}",f"{newv[1]:.2f}"],['旧係数の条件付き値 億円/年',f"{s['old_JPY_year']/1e8:.4f}",f"{new_value/1e8:.4f}"]]
md='# PR-03 訂正補遺 v0.1.1（非公開）\n\n'+p+'\n\n'+'\n'.join('| '+' | '.join(row)+' |' for row in [t[0],['---']*3]+t[1:])+'\n\n![対象面積比較](PR03_area_correction_PRIVATE.png)\n\n'+p2+'\n\n6集計経路で一致、差替2バンドGIS回読一致。他指標は再実行なし。HTML静的検証済・実ブラウザ未検証。\n'
(out/'CORRECTION_JA.md').write_text(md)
tab='<table>'+''.join('<tr>'+''.join('<'+('th' if n==0 else 'td')+'>'+html.escape(x)+'</'+('th' if n==0 else 'td')+'>' for x in r)+'</tr>' for n,r in enumerate(t))+'</table>'
im=base64.b64encode((out/'PR03_area_correction_PRIVATE.png').read_bytes()).decode()
body='<!doctype html><html lang="ja"><meta charset="utf-8"><title>PR-03 訂正補遺</title><style>body{font:18px system-ui;max-width:900px;margin:30px auto;padding:20px;color:#24424a}p{line-height:1.8}table{border-collapse:collapse;width:100%}th,td{border:1px solid #c5d4d4;padding:10px}th{background:#e7f2ef}img{max-width:100%}</style><h1>PR-03 訂正補遺 v0.1.1（非公開）</h1><p>'+html.escape(p)+'</p>'+tab+'<figure><img alt="面積訂正比較" src="data:image/png;base64,'+im+'"></figure><p>'+html.escape(p2)+'</p><p>6集計経路で一致、差替GIS回読一致。他指標再実行なし。実ブラウザ未検証。</p></html>'
(out/'CORRECTION_JA.html').write_text(body);assert base64.b64decode(im)==(out/'PR03_area_correction_PRIVATE.png').read_bytes()
assert all(info(v)==man['inputs'][k] for k,v in paths.items())
print(json.dumps(s,ensure_ascii=False))
