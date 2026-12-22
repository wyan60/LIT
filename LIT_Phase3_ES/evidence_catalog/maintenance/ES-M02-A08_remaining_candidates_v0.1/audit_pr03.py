"""PR03 source audit plus non-additive vegetable+flower ceiling; no facility suppression inference."""
import csv,sys,json,re,hashlib
from pathlib import Path
import xlrd
d=Path(sys.argv[1]);s=d/'source';out=d/'results_PRIVATE'
p={'croparea':s/'ag_croparea2015.xls','output':s/'ag_output2015.txt','h27area':Path('ES-M02-A07_completion_preflight_v0.1/COEFFICIENT_CANDIDATES.csv'),'roi':Path('private_pr03_correction_v011/municipality_H27_PR03_REPLACEMENT_PRIVATE.csv')}
manifest=json.loads((d/'PR03_INPUT_MANIFEST.json').read_text())
def sha(f):return hashlib.sha256(Path(f).read_bytes()).hexdigest()
assert manifest['code_sha256']==sha(__file__)
for k,v in p.items():assert manifest['inputs'][k]['sha256']==sha(v),k
cities={'藤沢市':'14205','茅ヶ崎市':'14207','海老名市':'14215','寒川町':'14321'}
ws=xlrd.open_workbook(str(p['croparea'])).sheet_by_index(0)
assert '販売目的の作物の類別' in ws.cell_value(1,0)
assert ws.row_values(11)[18]==ws.row_values(11)[20]==ws.row_values(11)[23]==ws.row_values(11)[25]=='ha'
crop={r[1]:r for r in (ws.row_values(i)for i in range(12,ws.nrows)) if r[1] in cities}
assert set(crop)==set(cities)
t=p['output'].read_text(); section=t.split('14       神奈川')[1].split('\f')[0]
n={r['city_code']:r for r in csv.DictReader(p['h27area'].open())if r['indicator']=='PR-05'}
roi={r['unit_id']:float(r['eligible_m2'])for r in csv.DictReader(p['roi'].open(encoding='utf-8-sig'))}
rows=[]
for city,k in cities.items():
 lines=[l for l in section.splitlines()if re.sub(r'\s','',l).startswith(city)]
 assert len(lines)==1
 # after exact municipality code: columns (1)...(10); - denotes none, X suppressed.
 nums=re.search(r'\b'+k[-3:]+r'\s+(.*)',lines[0]).group(1).split()
 assert len(nums)==10
 veg=int(nums[7].replace(',',''))*1e7;flower=int(nums[9].replace(',',''))*1e7
 a=crop[city];denom=float(n[k]['field_ha'])*10000
 assert a[20]=='X',a
 upper=(veg+flower)/denom
 rows.append({'municipality':city,'municipality_code':k,'year':2015,'vegetables_total_JPY':int(veg),'flowers_total_JPY':int(flower),'open_veg_ha':a[18],'facility_veg_ha':a[20],'open_flowers_ha':a[23],'facility_flowers_ha':a[25],'H27_field_ha':denom/10000,'veg_flower_gross_only_ceiling_JPY_m2_year':upper,'nonfacility_residual_JPY_m2_year':'','status':'HOLD_facility_veg_suppressed_not_additive'})
with (out/'PR03_SOURCE_AUDIT.csv').open('x',encoding='utf-8',newline='')as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
with (out/'PR03_ROI_CEILING_PRIVATE.csv').open('x',encoding='utf-8',newline='')as f:
 rr=[{'municipality_code':r['municipality_code'],'corrected_eligible_field_m2':roi[r['municipality_code']],'veg_flower_ceiling_JPY_year_under_uniform_allocation':roi[r['municipality_code']]*r['veg_flower_gross_only_ceiling_JPY_m2_year'],'status':'audit_only_not_PR03_valuation_not_add_with_PR04'}for r in rows]
 w=csv.DictWriter(f,fieldnames=list(rr[0]));w.writeheader();w.writerows(rr)
print(json.dumps(rows,ensure_ascii=False,indent=2))
assert all(sha(v)==manifest['inputs'][k]['sha256'] for k,v in p.items())
