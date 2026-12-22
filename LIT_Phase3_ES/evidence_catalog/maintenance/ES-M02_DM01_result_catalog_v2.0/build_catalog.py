#!/usr/bin/env python3
"""Build an index of archived LIT results, never rerun upstream models."""
import csv, json, hashlib, sqlite3, zipfile, io, collections, html, base64, sys, re, pathlib, shutil, platform, subprocess
from decimal import Decimal
from html.parser import HTMLParser
D=pathlib.Path(__file__).resolve().parent
R=D.parent; P=D/'private'; U=D/'public'; O=D/'delivery'
cfg=json.loads((D/'config.json').read_text())
VERSION=cfg['version']; cp=R/cfg['checkpoint']
def H(b): return hashlib.sha256(b).hexdigest()
def sha(p): return H(p.read_bytes())
def csvbytes(b): return list(csv.DictReader(io.StringIO(b.decode('utf-8-sig'))))
def readcsv(p):return csvbytes(p.read_bytes())
def writecsv(p,rows,fields=None):
    fields=fields or list(rows[0])
    with p.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fields,extrasaction='ignore',lineterminator='\n'); w.writeheader();w.writerows(rows)
def dump(p,x):p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
def check(cond,msg):
    if not cond: raise AssertionError(msg)
inputs=[]
def record(p):
    inputs.append(dict(path=str(p.relative_to(R)),bytes=p.stat().st_size,sha256=sha(p)))
    return p
old=readcsv(record(cp/'private/ARTIFACT_INVENTORY_PRIVATE.csv'))
cpzip=next((cp/'delivery').glob('*.zip'))
with zipfile.ZipFile(record(cpzip)) as z:
    check(z.read('ARTIFACT_INVENTORY_PRIVATE.csv')==(cp/'private/ARTIFACT_INVENTORY_PRIVATE.csv').read_bytes(),'checkpoint index equality')
# Library IDs are read from private local receipt; not in public code/config/metadata.
newids=json.loads((P/'increment_receipts.json').read_text())
archives=[]; members=[]; source_paths={}
def add(stage,name,sha_expected,size,rb,delivery,libid,role,prior_proof):
    f=rb/name; g=delivery/name
    check(f.stat().st_size==int(size) and sha(f)==sha_expected and sha(g)==sha_expected,name)
    record(f)
    a=dict(stage=stage,archive_name=name,bytes=int(size),sha256=sha_expected,role=role,
           prior_Library_byte_readback=prior_proof,local_readback_rehash='PASS',
           fresh_Library_download_this_run='NOT_PERFORMED',zip_crc='NA',member_count=0,
           library_file_id=libid,local_prior_readback=str(f.relative_to(R)))
    if name.endswith('.zip'):
        with zipfile.ZipFile(f) as z:
            check(z.testzip() is None,name+' CRC')
            nn=z.namelist(); check(len(nn)==len(set(nn)),name+' unique member names')
            for i in z.infolist():
                if i.is_dir():continue
                b=z.read(i); members.append(dict(archive_name=name,member=i.filename,bytes=len(b),sha256=H(b)))
            a['zip_crc']='PASS';a['member_count']=sum(not i.is_dir() for i in z.infolist())
    archives.append(a);source_paths[name]=f
for row in old:
    rb=R/row['previous_readback_dir']; delivery=R/row['previous_readback_dir'].replace('private_readback','private_delivery')
    add(row['stage'],row['archive_name'],row['registered_SHA256'],row['bytes'],rb,delivery,row['library_file_id'],'computational_archive','checkpoint_v1.0_prior_verified')
for stage,dirname in cfg['increments'].items():
    root=R/dirname;m=json.loads(record(root/'public/RUN_MANIFEST.json').read_text())
    for name,a in m['private_artifacts'].items():
        check(a['readback']=='byte_equal',name+' receipt')
        add(stage,name,a['sha256'],a['bytes'],root/'readback',root/'delivery',newids[name],'computational_archive','stage_manifest_byte_equal')
# Previous catalog is a management artifact, not counted twice as a computational result.
for f in sorted((cp/'delivery').iterdir()):
    if f.suffix not in ('.zip','.html'):continue
    add('DM01-v1',f.name,sha(f),f.stat().st_size,cp/'readback',cp/'delivery',newids[f.name],'management_archive','checkpoint_prior_readback')
check(len(archives)==23,'archive count')
def getzip(stage):
    return next(a['archive_name'] for a in archives if a['stage']==stage and a['archive_name'].endswith('.zip'))
def read(stage,member):
    with zipfile.ZipFile(source_paths[getzip(stage)]) as z:return z.read(member)
a05=csvbytes(read('A05','parallel_totals_PRIVATE.csv'))
check(len(a05)==81,'81 historical totals')
z03={r['metric_key']:r for r in a05 if r['series']=='Z03'}
check(len(z03)==27,'27 legacy metrics')
d05=getzip('A05');d07=getzip('A07');d08=getzip('A08')
roles={
'EC01_mean':'CURRENT_DIAGNOSTIC','EC01_stock':'CURRENT_DIAGNOSTIC','EC02_3':'SENSITIVITY','EC02_5':'CURRENT_DIAGNOSTIC','EC02_7':'SENSITIVITY',
'PR01_Forest2024':'CURRENT_DIAGNOSTIC','PR02_Paddy2015':'CURRENT_DIAGNOSTIC','PR02_Paddy2024':'SENSITIVITY','PR03_FieldLegacy':'REFERENCE_NONADDITIVE',
'PR04_GH_low':'SENSITIVITY','PR04_GH_standard':'CURRENT_DIAGNOSTIC','PR04_GH_high':'SENSITIVITY','PR05_CommerceLegacy':'SUPERSEDED_LEGACY','PR06_IndustryLegacy':'SUPERSEDED_LEGACY',
'EN01':'CURRENT_DIAGNOSTIC','EN02_NID':'CURRENT_DIAGNOSTIC','EN02_legacy':'SENSITIVITY','EN01_K14':'REFERENCE','EN02_K14':'REFERENCE','EN03':'SUPERSEDED_LEGACY',
'EN04_primary_Q1':'SENSITIVITY','EN04_primary_median':'CURRENT_DIAGNOSTIC','EN04_primary_Q3':'SENSITIVITY','EN04_electric_Q1':'SENSITIVITY','EN04_electric_median':'CURRENT_DIAGNOSTIC','EN04_electric_Q3':'SENSITIVITY','EN04_CO2':'HOLD'}
notes={
'EC01_mean':'Raw price unit assumption; no official valuation adoption.','EC01_stock':'Raw price × area assumption; stock proxy only; price unit HOLD.','EC02_3':'3% hypothetical rate; not actual income.','EC02_5':'User-agreed 5% hypothesis; not an approved market rate or actual income.','EC02_7':'7% hypothetical rate; not actual income.',
'PR01_Forest2024':'Forest proxy, separate from stock.','PR02_Paddy2015':'2015 scenario baseline.','PR02_Paddy2024':'2024 inter-year comparison scenario; not additive.',
'PR03_FieldLegacy':'A03 correction, Fujisawa legacy conditional only; nonfacility residual not verified; never add to PR04.','PR04_GH_low':'GH A/B supported area scenario; not additive.','PR04_GH_standard':'GH A/B conditional standard; not PR03 overlap proof.','PR04_GH_high':'GH A/B supported area scenario; not additive.',
'PR05_CommerceLegacy':'Historical partial proxy; A07 candidate supersedes for lookup.','PR06_IndustryLegacy':'Historical partial proxy; A07 candidate supersedes for lookup.',
'EN01':'A04 NID environmental stock proxy.','EN02_NID':'NID signed net annual flux; keep original sign.','EN02_legacy':'Legacy alternative signed flux; do not sum.','EN01_K14':'Prior K14 reference, not additive.','EN02_K14':'Prior K14 reference, not additive.','EN03':'K14 Z03 legacy households-based emissions; A08 expands unit-level allocation.','EN04_CO2':'All-fuel CO2 HOLD; electricity alone cannot substitute.'}
def denom(k):
    return 'households' if k=='EN03' else ('eligible non-pure-residential GFA m²' if k.startswith('EN04') else 'eligible area m²')
metrics=[]; vals=[]
def addmetric(key,ind,unit,role,scope,archive,member,selector,notes,value,eligible='',covered='',coverage='',denominator='',origin=''):
    metrics.append(dict(metric_key=key,indicator=ind,unit=unit,selection=role,scope=scope,origin_stage=origin,source_archive=archive,source_member=member,source_selector=selector,denominator=denominator,scientific_approval='NOT_APPROVED',notes=notes))
    vals.append(dict(metric_key=key,roi_value_exact=value,eligible_quantity_exact=eligible,covered_quantity_exact=covered,coverage_ratio_exact=coverage,missing='YES' if value=='' else 'NO'))
for k,r in z03.items():
    origin='A01/A02' if k.startswith('EC') else 'A03' if k.startswith('PR') else 'A04'
    if k=='PR03_FieldLegacy':origin='A03-correction'
    addmetric(k,r['indicator'],r['unit'],roles[k],'Z03 archived ROI total',d05,'parallel_totals_PRIVATE.csv','series=Z03; metric_key='+k,notes.get(k,'DECC conditional supported GFA only; Q1/median/Q3 alternatives.'),r['value'],r['eligible_quantity'],r['covered_quantity'],r['coverage_ratio'],denom(k),origin)
for r in csvbytes(read('A07','scenario_summary_PRIVATE.csv')):
    i=r['indicator'];k=i.replace('-','')+'_Municipal2015'
    check(Decimal(r['eligible_m2'])==Decimal(r['new_covered_m2']),'A07 support')
    addmetric(k,i,'JPY/year','CURRENT_DIAGNOSTIC','2015 municipal proxy eligible area',d07,'scenario_summary_PRIVATE.csv','indicator='+i+'; conditional_JPY_year','Complete eligible-area coefficient support, not independent accuracy or individual output.',r['conditional_JPY_year'],r['eligible_m2'],r['new_covered_m2'],'1','eligible area m²','A07')
s=json.loads(read('A08','SUMMARY_PRIVATE.json'),parse_float=Decimal)
lab=s['labels']; tot=s['totals']
check(s['all_fuel_CO2'] is None and s['scientific_approval'] is False,'A08 HOLD')
for j,k,i,u,role,n,den in [
(0,'EN03_Households2015','EN-03','households','AUXILIARY','2015 census area-weighted allocated households, not household enumeration.','households'),
(1,'EN03_Spatial2023Factor','EN-03','t-CO2/year','CURRENT_DIAGNOSTIC','2015 household allocation × 2023 factor; matched archived K14, not actual local emissions.','households'),
(2,'EN04_SupportedGFA','EN-04','m²','AUXILIARY','Conditional DECC supported non-pure-residential GFA, not all buildings.','eligible non-pure-residential GFA m²'),
(3,'EN04_ElectricCO2_Q1','EN-04','t-CO2/year','SENSITIVITY','Electricity-only supplier FY2015 scenario; not total fuel CO2.','eligible non-pure-residential GFA m²'),
(4,'EN04_ElectricCO2_median','EN-04','t-CO2/year','CURRENT_DIAGNOSTIC','Electricity-only supplier FY2015 scenario; not total fuel CO2.','eligible non-pure-residential GFA m²'),
(5,'EN04_ElectricCO2_Q3','EN-04','t-CO2/year','SENSITIVITY','Electricity-only supplier FY2015 scenario; not total fuel CO2.','eligible non-pure-residential GFA m²')]:
    e=str(tot[0]) if j<=1 else z03['EN04_electric_median']['eligible_quantity']
    c=str(tot[0]) if j<=1 else str(tot[2])
    cov='1' if j<=1 else z03['EN04_electric_median']['coverage_ratio']
    addmetric(k,i,u,role,'A08 spatial allocation' if j<=1 else 'A08 conditional electricity support',d08,'SUMMARY_PRIVATE.json','labels['+str(j)+']='+lab[j]+'; totals['+str(j)+']',n,str(tot[j]),e,c,cov,den,'A08')
addmetric('PR03_NonfacilityResidual','PR-03','JPY/year','HOLD','Four municipality nonfacility field output',d08,'PR03_SOURCE_AUDIT.csv','facility vegetable area suppressed; no residual value','NULL; gross output/ceiling is nonadditive audit evidence, not a PR03 amount.','','','','','eligible nonfacility area unverified','A08')
check(len(metrics)==36 and len({m['indicator'] for m in metrics})==12,'36 rows, 12 indicators')
check({v['metric_key'] for v in vals if v['missing']=='YES'}=={'PR03_NonfacilityResidual','EN04_CO2'},'precise NULLs')
# Index existing relevant unit-series, original GIS, coefficients and stale snapshots.
loc=[]
def locator(stage,member,scope,role):
    name=getzip(stage); check(any(x['archive_name']==name and x['member']==member for x in members),name+':'+member)
    loc.append(dict(stage=stage,archive_name=name,member=member,scope=scope,role=role))
for member in ['evaluation_PRIVATE.sqlite','evaluation_values_PRIVATE.csv','evaluation_units_PRIVATE.csv','parallel_totals_PRIVATE.csv','viewer_payload_PRIVATE.json']:
    locator('A05',member,'A05 Z03 / GH50 / GH75','baseline snapshot; A07/A08 update separately')
for member in ['profile_units_PRIVATE.csv','profile_values_PRIVATE.csv','zone_class_composition_PRIVATE.csv','GH50_GH75_sensitivity_PRIVATE.csv']:
    locator('A06',member,'stock-flow profiles','historical A05 snapshot; not refreshed with A07/A08')
for stem in ['Z03','Z03_class16','class16','GH50_polygon','GH75_polygon','municipality_H27']:
    locator('A07',stem+'_PR0506_PRIVATE.csv',stem,'latest PR05/06 diagnostic')
for stem in ['Z03','Z03_Fine15','GH50_polygon','GH75_polygon','Z03_GH50_class16','Z03_GH75_class16']:
    locator('A08',stem+'_EN_increment_PRIVATE.csv',stem,'EN03 allocation / EN04 electricity conditional')
for stage,member,scope,role in [
('A01','GIS_and_report/landprice_surface_10m_v080_DIAGNOSTIC_PRIVATE.tif','10m land-price','original frozen diagnostic'),
('A01','GIS_and_report/integrated_road_segments_v080_DIAGNOSTIC_PRIVATE.gpkg','road segments','original frozen diagnostic'),
('A01','GIS_and_report/chigasaki_parcel_proxy_v080_DIAGNOSTIC_PRIVATE.gpkg','parcels','original frozen diagnostic'),
('A02','GIS_and_report/candidate_landscape16_GH50_GH75_PRIVATE.tif','landscape 16','candidate class grid'),
('A02','GIS_and_report/homogeneous_polygons_candidates_PRIVATE.gpkg','GH50/GH75','candidate polygon IDs'),
('A03','GIS_and_report/PR_denominator_and_proxy_PRIVATE.tif','productivity','original except PR03 correction; A07 increments separate'),
('A03-correction','correction/PR03_replacement_PRIVATE.tif','PR03','legacy diagnostic only; nonfacility HOLD'),
('A04','GIS_and_report/EN_cell_diagnostic_PRIVATE.tif','environment','original diagnostic'),
('A07','PR0506_municipal2015_PRIVATE.tif','10m PR05/06','latest candidate raster'),
('A07','workflow/COEFFICIENT_CANDIDATES.csv','municipal coefficient candidates','not approved'),
('A08','EN03_EN04_increment_PRIVATE.tif','10m EN03 / EN04','latest 6-band candidate raster'),
('A08','PR03_SOURCE_AUDIT.csv','PR03 source audit','HOLD; no residual'),
('A08','PR03_ROI_CEILING_PRIVATE.csv','PR03 gross ceiling','reference only; never substitute or add'),
('A08','workflow/SOURCE_MANIFEST.json','original source lineage','private original snapshots')]: locator(stage,member,scope,role)
for m in metrics:
    check(any(x['archive_name']==m['source_archive'] and x['member']==m['source_member'] for x in members),m['metric_key'])
writecsv(P/'ARTIFACT_INDEX_PRIVATE.csv',archives)
writecsv(P/'MEMBER_INDEX_PRIVATE.csv',members)
writecsv(P/'RESULT_VALUES_PRIVATE.csv',[dict(m,**{k:v for k,v in a.items() if k!='metric_key'}) for m,a in zip(metrics,vals)])
writecsv(P/'A05_PARALLEL_TOTALS_REUSED_PRIVATE.csv',a05)
writecsv(U/'METRIC_CATALOG.csv',metrics)
writecsv(U/'SERIES_LOCATOR.csv',loc)
writecsv(U/'ARCHIVE_INDEX.csv',archives,[k for k in archives[0] if k not in ('library_file_id','local_prior_readback')])
# Exact decimal text is preserved; NULL amounts are stored as SQL NULL (not zero).
db=P/'RESULT_CATALOG_PRIVATE.sqlite'
check(not db.exists(),'do not overwrite catalog')
con=sqlite3.connect(db)
def table(name,rows):
    keys=list(rows[0]);con.execute('CREATE TABLE '+name+' ('+','.join('"'+k+'" TEXT' for k in keys)+')')
    con.executemany('INSERT INTO '+name+' VALUES ('+','.join('?' for k in keys)+')',[[str(r[k]) if r[k]!='' else None for k in keys] for r in rows])
for n,rows in [('artifact_index',archives),('member_index',members),('metric_catalog',metrics),('roi_values',vals),('a05_parallel_totals',a05),('series_locator',loc)]:table(n,rows)
con.execute('CREATE UNIQUE INDEX metric_key ON metric_catalog(metric_key)')
con.execute('CREATE UNIQUE INDEX roi_key ON roi_values(metric_key)')
con.execute('CREATE UNIQUE INDEX member_key ON member_index(archive_name,member)')
con.execute('CREATE VIEW current_diagnostic AS SELECT m.*,v.roi_value_exact,v.eligible_quantity_exact,v.covered_quantity_exact,v.coverage_ratio_exact FROM metric_catalog m JOIN roi_values v USING(metric_key) WHERE m.selection IN ("CURRENT_DIAGNOSTIC","HOLD","AUXILIARY")')
con.commit(); check(con.execute('PRAGMA integrity_check').fetchone()[0]=='ok','SQLite integrity')
check(con.execute('SELECT count(*) FROM roi_values WHERE roi_value_exact IS NULL').fetchone()[0]==2,'SQL NULL')
check(con.execute('SELECT count(*) FROM metric_catalog JOIN roi_values USING(metric_key)').fetchone()[0]==36,'SQLite join')
con.close()
# Independent input hashes before/after.
for x in inputs:check(sha(R/x['path'])==x['sha256'],'inputs unchanged')
dump(P/'INPUT_MANIFEST_PRIVATE.json',inputs)
dump(U/'INPUT_MANIFEST.json',{'base_commit':cfg['base_commit'],'archived_files':[dict(archive_name=a['archive_name'],sha256=a['sha256'],bytes=a['bytes']) for a in archives],'reuse':'previous byte-verified local copies; no fresh old Library transfer','counts':{'A05_parallel_totals':len(a05)}})
roles_count=dict(collections.Counter(m['selection'] for m in metrics))
summary={'computational_artifacts':21,'management_artifacts':2,'archives':len(archives),'zip_members':len(members),'metric_rows':len(metrics),'indicators':12,'role_counts':roles_count,'historical_parallel_total_rows':len(a05),'series_locators':len(loc),'NULL_rows':2,'upstream_recomputed':False,'scientific_approval':False,'input_hashes_unchanged':True,'sqlite_integrity':'PASS','zip_crc':'PASS','source_member_joins':'PASS','old_Library_fresh_readback':'NOT_PERFORMED'}
dump(U/'VALIDATION.json',summary)
# Save exact archived visual assets in private report; public figure contains no ROI values.
fig=P/'figures';fig.mkdir()
for stage,name in [('A07','coverage_PRIVATE.png'),('A08','EN03_EN04_maps_PRIVATE.png')]: (fig/name).write_bytes(read(stage,name))
svg='''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="300" viewBox="0 0 1000 300"><rect width="1000" height="300" fill="#f4f7f5"/><g font-family="sans-serif" fill="#173d35"><text x="32" y="42" font-size="24" font-weight="bold">LIT ES-M02 | Result catalog v2.0</text><g fill="#d8e9e0" stroke="#477968" stroke-width="2"><rect x="32" y="82" width="270" height="152" rx="12"/><rect x="365" y="82" width="270" height="152" rx="12"/><rect x="698" y="82" width="270" height="152" rx="12"/></g><g font-size="19" font-weight="bold"><text x="51" y="115">A01–A06 baseline</text><text x="384" y="115">A07–A08 increments</text><text x="717" y="115">DM01 result catalog</text></g><g font-size="16"><text x="51" y="151">17 existing artifacts</text><text x="51" y="179">A05 / A06 retained</text><text x="51" y="207">No recalculation</text><text x="384" y="151">4 added artifacts</text><text x="384" y="179">PR05/06, EN03/04</text><text x="384" y="207">PR03 residual HOLD</text><text x="717" y="151">12 indicators / 36 rows</text><text x="717" y="179">2 NULL metrics</text><text x="717" y="207">Exact archive/member lookup</text></g><path d="M309 158H355l-12-8m12 8-12 8M642 158H688l-12-8m12 8-12 8" fill="none" stroke="#477968" stroke-width="3"/><text x="32" y="273" font-size="16">Diagnostic results only • Privacy preserved • Existing versions immutable</text></g></svg>'''
(U/'catalog_flow.svg').write_text(svg)
shutil.copyfile(U/'catalog_flow.svg',fig/'catalog_flow.svg')
decision="""# 判断記録 v2.0
- REUSE: A01〜A08保存済み成果、原単位、実行証跡。A05 81集計行をそのまま保全。旧計算の再実行なし。
- UPDATE: 指標別の参照先のみ。PR05/06はA07、EN03と電力CO₂はA08。A05 ViewerとA06 profilesは旧スナップショット。
- NEW: 結果・出典・所在の連結カタログ、メンバーSHA、SQLite、図版付き報告。正式値への昇格ではない。
- HOLD: PR03非施設残差、EN04全燃料CO₂、路線価単位/正式利用、原単位と科学的承認。5%は仮説。外部関係/Nexusは後工程。
- 平行系列Z03/GH50/GH75や異なる年次・単位・ストック/フローを足さない。PR03旧値とPR04を加算しない。欠測はNULL。
- 過去Library原本は今回再取得せず、既回読コピーを登録SHAと照合。新成果のみ新規保存と回読。
"""
(U/'DECISIONS.md').write_text(decision)
intro=f"""# ES-M02 DM01 計算結果カタログ v2.0
2026-12-22｜A01〜A08｜非破壊棚卸し

既存成果から結果を検索できるカタログ。上流計算は実行していない。計算成果21ファイル（旧17＋追加4）、管理成果2ファイル、ZIPメンバー{len(members)}件を登録SHA・既回読コピー・CRCと照合した。12指標、36指標・シナリオ行、A05旧81系列行、{len(loc)}参照先。2指標行はNULL。科学的承認と計算実行を区別する。

## 参照方針
A01〜A06を保存し、PR05/06はA07の市町2015代理、EN03はA08の細分配分、EN04はA08の電力由来条件付きCO₂を検索上の最新候補とする。A05 Viewer/A06は旧版として保持。PR03非施設残差とEN04全燃料CO₂はHOLD。5%は仮説であり正式率ではない。ストックとフローを合算せず、Nexusは別工程。

## 利用方法
METRIC_CATALOG.csv の metric_key から、アーカイブ名・メンバー・抽出条件を引く。SERIES_LOCATOR.csv はGIS・集計・原単位の参照先。非公開SQLiteの current_diagnostic ビューは現在の候補とHOLDを返す。数値は原文の十進文字列、欠測はSQL NULL。GISや個々の数値はLibraryの元ZIPを参照し、再配布しない。

## 検証
登録SHA一致、ZIP CRC、全参照メンバー存在、SQLite integrity_check、入力SHA不変、NULL 2行。旧Libraryファイルの今回新規回読は未実施（既回読コピー照合）。正式価格・原単位・科学的妥当性は未承認。HTML静的表示構造と図版・内部リンクは検査、ブラウザ実表示は別途確認。
"""
def esc(x):return html.escape(str(x))
def table_html(rows,fields):
    return '<table><thead><tr>'+''.join('<th>'+esc(k)+'</th>' for k in fields)+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+esc(r.get(k,'') if r.get(k,'')!='' else 'NULL')+'</td>' for k in fields)+'</tr>' for r in rows)+'</tbody></table>'
def figure(p):
    mime='image/svg+xml' if p.suffix=='.svg' else 'image/png'
    return '<figure><img alt="'+esc(p.name)+'" src="data:'+mime+';base64,'+base64.b64encode(p.read_bytes()).decode()+'"><figcaption>'+esc(p.name)+'</figcaption></figure>'
def md_table(rows,keys):
    return '| '+' | '.join(keys)+' |\n| '+' | '.join(['---']*len(keys))+' |\n'+''.join('| '+' | '.join(str(r.get(k,'') or 'NULL').replace('|','\\|') for k in keys)+' |\n' for r in rows)
public_fields=['indicator','metric_key','selection','origin_stage','unit','notes']
private_fields=['indicator','metric_key','selection','roi_value_exact','unit','coverage_ratio_exact','origin_stage']
allrows=[dict(m,**{k:v for k,v in a.items() if k!='metric_key'}) for m,a in zip(metrics,vals)]
for private in [False,True]:
    out=P if private else U; fs=[fig/'catalog_flow.svg',fig/'coverage_PRIVATE.png',fig/'EN03_EN04_maps_PRIVATE.png'] if private else [U/'catalog_flow.svg']
    fields=private_fields if private else public_fields; rows=allrows if private else metrics
    md=intro+'\n## 指標・シナリオ一覧\n'+md_table(rows,fields)+'\n## 図版\n'+''.join('!['+f.name+']('+str(f.relative_to(out))+')\n\n' for f in fs)
    (out/'TECHNICAL_REPORT_JA.md').write_text(md)
    # Self-contained HTML, internal anchors only; static exact source figure verification.
    body=''.join('<p>'+esc(x)+'</p>' for x in intro.split('\n') if x and not x.startswith('#'))
    page='<!doctype html><html lang="ja"><meta charset="utf-8"><title>ES-M02 DM01 結果カタログ v2.0</title><style>body{font:16px/1.65 system-ui,sans-serif;margin:32px auto;max-width:1250px;padding:0 20px;color:#19342f}h1,h2{color:#174e40}table{border-collapse:collapse;width:100%;font-size:13px}th,td{border:1px solid #cbdad3;padding:8px;text-align:left;overflow-wrap:anywhere}th{background:#deeee6}tr:nth-child(even){background:#f4f8f6}figure{margin:20px 0}img{max-width:100%;height:auto}figcaption{font-size:13px;color:#546b63}a{color:#174e40}</style><h1>ES-M02 DM01 計算結果カタログ v2.0</h1><nav><a href="#summary">概要</a> · <a href="#metrics">指標一覧</a> · <a href="#figures">図版</a></nav><h2 id="summary">概要・検証</h2>'+body+'<h2 id="metrics">指標・シナリオ</h2>'+table_html(rows,fields)+'<h2 id="figures">図版</h2>'+''.join(figure(f) for f in fs)+'</html>'
    hp=out/'TECHNICAL_REPORT_JA.html';hp.write_text(page)
    class Parser(HTMLParser):
        def __init__(self):super().__init__();self.ids=set();self.href=[];self.img=[]
        def handle_starttag(self,tag,attrs):
            a=dict(attrs)
            if 'id' in a:self.ids.add(a['id'])
            if tag=='a':self.href.append(a['href'])
            if tag=='img':self.img.append(a['src'])
    parser=Parser();parser.feed(page);check(all(h[1:] in parser.ids for h in parser.href),'anchor links')
    check([base64.b64decode(s.split(',',1)[1]) for s in parser.img]==[f.read_bytes() for f in fs],'embedded figure bytes')
    for f in fs:check(f.exists(),'MD figure path')
summary.update({'HTML_static_embeds_and_links':'PASS','actual_browser':'NOT_VERIFIED','private_figures':3,'public_figures':1})
dump(U/'VALIDATION.json',summary)
dump(U/'ENVIRONMENT.json',{'python':sys.version.split()[0],'sqlite':sqlite3.sqlite_version,'platform':platform.system(),'dependencies':'Python stdlib only'})
print(json.dumps(summary,ensure_ascii=False,indent=2))
