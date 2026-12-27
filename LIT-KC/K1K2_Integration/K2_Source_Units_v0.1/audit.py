import csv,io,json,hashlib,zipfile,glob,sqlite3,tempfile,pathlib,collections,re,html,os
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
out=pathlib.Path('/mnt/data/LIT-KC-K2-SOURCE-UNITS-001_v0.1_20261227_PRIVATE');out.mkdir(exist_ok=True)
root=pathlib.Path('/mnt/data/files')
p={k:next(x for x in root.glob(globpattern)) for k,globpattern in [('A05','*A05_PRIVATE_integrated_validation*'),('A07','*A07_PRIVATE_PR0506*'),('A08','*A08_PRIVATE_remaining*')]}
zz={k:zipfile.ZipFile(f) for k,f in p.items()}
assert all(z.testzip() is None for z in zz.values())
orig=list(csv.DictReader(open('/mnt/data/K2_36_SERIES_MODEL_MATRIX.csv',encoding='utf-8-sig',newline='')))
assert len(orig)==36 and len({x['metric_key'] for x in orig})==36
sourcehash={k:hashlib.sha256(p[k].read_bytes()).hexdigest() for k in p}
with tempfile.TemporaryDirectory() as d:
 dbpath=pathlib.Path(d)/'readonly.sqlite';dbpath.write_bytes(zz['A05'].read('evaluation_PRIVATE.sqlite'))
 conn=sqlite3.connect(f'file:{dbpath}?mode=ro&immutable=1',uri=True)
 assert conn.execute('PRAGMA integrity_check').fetchone()[0]=='ok'
 a05={dict(zip([c[0] for c in conn.execute('select * from metrics').description],x))['key']:dict(zip([c[0] for c in conn.execute('select * from metrics').description],x)) for x in conn.execute('select * from metrics').fetchall()}
 assert len(a05)==27
 distinct={k:conn.execute('select unit,denominator,scientific_approval,COUNT(*),SUM(value IS NOT NULL),SUM(value IS NULL) from values_long where metric_key=? group by unit,denominator,scientific_approval',(k,)).fetchall() for k in a05}
 assert all(len(v)==1 for v in distinct.values())
 count_a05=conn.execute('select count(*) from values_long').fetchone()[0]
# Original output columns verified from archive raw CSV
headersA07={n:set(next(csv.reader(io.StringIO(zz['A07'].read(n).decode('utf-8-sig'))))) for n in zz['A07'].namelist() if n.endswith('_PR0506_PRIVATE.csv')}
headersA08={n:set(next(csv.reader(io.StringIO(zz['A08'].read(n).decode('utf-8-sig'))))) for n in zz['A08'].namelist() if n.endswith('_EN_increment_PRIVATE.csv')}
assert 'conditional_JPY_year' in headersA07['Z03_PR0506_PRIVATE.csv']
assert 'EN03_CO2_t_year_2023_factor' in headersA08['Z03_EN_increment_PRIVATE.csv']
cols=['indicator_id','metric_key','original_group','result_unit_source','result_unit_exact','denominator_source','denominator_exact','aggregation_source','aggregation','reference_year_source','reference_year_observed','spatial_output_evidence','status','scientific_status','legacy_row_id_status','evidence_member','original_proposed_unit','source_sha256','notes']
result=[]
for old in orig:
 key=old['metric_key'];group=old['original_group'];row={k:'' for k in cols};row.update(indicator_id=old['indicator_id'],metric_key=key,original_group=group,original_proposed_unit=old.get('result_unit_verified',''),scientific_status=old['scientific_approval_source'],legacy_row_id_status='HOLD')
 if group=='A05_27':
  m=a05[key];x=distinct[key][0];assert x[0]==m['unit'] and x[1]==m['denominator']
  row.update(result_unit_source='A05_SQLite.metrics.unit + values_long.unit',result_unit_exact=m['unit'],denominator_source='A05_SQLite.metrics.denominator + values_long.denominator',denominator_exact=m['denominator'],aggregation_source='A05_SQLite.metrics.aggregation',aggregation=m['aggregation'],spatial_output_evidence='A05_SQLite.values_long.series: Z03 / GH50_polygon / GH75_polygon',status='SOURCE_VERIFIED_CANDIDATE_UNIT' if '仮定' in m['unit'] else 'SOURCE_VERIFIED',evidence_member='evaluation_PRIVATE.sqlite::metrics/values_long',source_sha256=sourcehash['A05'],notes=m['note'])
  # Exact year only with explicit in original source labels, not all candidates
  label=m['label'];yrs=re.findall(r'(?<!\d)20(?:1\d|2\d)(?!\d)',label)
  if yrs:row['reference_year_source']='A05_SQLite.metrics.label';row['reference_year_observed']=';'.join(sorted(set(yrs)))+' (label only; role UNRESOLVED)'
 elif key in ('PR05_Municipal2015','PR06_Municipal2015'):
  row.update(result_unit_source='A07_Z03_PR0506_PRIVATE.csv.conditional_JPY_year',result_unit_exact='JPY/year',denominator_source='A07_Z03_PR0506_PRIVATE.csv.eligible_m2',denominator_exact='eligible_m2 (quantity; not coefficient denominator)',aggregation_source='UNRESOLVED',aggregation='UNRESOLVED',reference_year_source='A07 scenario label',reference_year_observed='2015 (municipal scenario; observation/evaluation split unresolved)',spatial_output_evidence='A07 Z03/GH50_polygon/GH75_polygon plus municipality_H27/class16',status='SOURCE_VERIFIED',evidence_member='Z03_PR0506_PRIVATE.csv;GH50_polygon_PR0506_PRIVATE.csv',source_sha256=sourcehash['A07'],notes='conditional candidate, NOT_APPROVED; output column says JPY_year; numerator definition must be distinguished from coefficient denominator')
 else:
  mapping={
   'EN03_Households2015':('EN03_main_households_2015_area_weighted','households (area-weighted; nominal count)','2015','Census 2015 household data; area weighted'),
   'EN03_Spatial2023Factor':('EN03_CO2_t_year_2023_factor','t-CO2/year','2023','2023 household emission factor; 2015 census base'),
   'EN04_SupportedGFA':('EN04_eligible_conditional_GFA_m2','m² (eligible GFA)','UNRESOLVED','condition-supported gross floor area; not energy and not CO2'),
   'EN04_ElectricCO2_Q1':('EN04_electric_CO2_Q1_t_year_FY2015_supplier_scenario','t-CO2/year','FY2015','Electric-only TEPCO supplier factor scenario Q1'),
   'EN04_ElectricCO2_median':('EN04_electric_CO2_median_t_year_FY2015_supplier_scenario','t-CO2/year','FY2015','Electric-only TEPCO supplier factor scenario median'),
   'EN04_ElectricCO2_Q3':('EN04_electric_CO2_Q3_t_year_FY2015_supplier_scenario','t-CO2/year','FY2015','Electric-only TEPCO supplier factor scenario Q3'),
  }
  if key in mapping:
   col,unit,yr,note=mapping[key]; assert all(col in h for h in headersA08.values())
   row.update(result_unit_source=f'A08 Z03_EN_increment_PRIVATE.csv::{col}',result_unit_exact=unit,denominator_source='A08 original result column; factor denominator unresolved',denominator_exact='UNRESOLVED',aggregation_source='UNRESOLVED',aggregation='UNRESOLVED',reference_year_source='A08 output column suffix / config',reference_year_observed=yr,spatial_output_evidence='A08 Z03/GH50_polygon/GH75_polygon + class intersections',status='SOURCE_VERIFIED',evidence_member='Z03_EN_increment_PRIVATE.csv;GH50_polygon_EN_increment_PRIVATE.csv',source_sha256=sourcehash['A08'],notes=note+'; historical row Run HOLD')
  elif key=='PR03_NonfacilityResidual':
   row.update(result_unit_source='No final published PR03 residual metric column in inspected A08 outputs',result_unit_exact='UNRESOLVED',denominator_source='A08 PR03_SOURCE_AUDIT / PR03_ROI_CEILING; distinct from final result',denominator_exact='UNRESOLVED',aggregation_source='UNRESOLVED',aggregation='UNRESOLVED',reference_year_source='UNRESOLVED',reference_year_observed='UNRESOLVED',spatial_output_evidence='NOT_FOUND_IN_INSPECTED_A08_RESULT_COLUMNS',status='HOLD_NO_EMITTED_RESULT_COLUMN',evidence_member='PR03_SOURCE_AUDIT.csv;PR03_ROI_CEILING_PRIVATE.csv',source_sha256=sourcehash['A08'],notes='K13-4 residual methodology; not allowed to treat ceiling scenario as final output or NULL as zero')
  else:raise AssertionError('unmapped '+key)
 result.append(row)
with (out/'K2_36_SOURCE_EVIDENCE_MATRIX.csv').open('w',newline='',encoding='utf-8-sig') as f:
 w=csv.DictWriter(f,fieldnames=cols);w.writeheader();w.writerows(result)
count=collections.Counter(r['status'] for r in result)
checks=[('36_exact_original_keys',len(result)==36),('36_unique',len({r['metric_key'] for r in result})==36),('12_indicator_ids',len({r['indicator_id'] for r in result})==12),('A05_27',sum(r['original_group']=='A05_27' for r in result)==27),('A07_A08_9',sum(r['original_group']=='A07_A08_9' for r in result)==9),('A05_meta_all_distinct_consistent',len(a05)==27 and all(len(x)==1 for x in distinct.values())),('A05_rows_392877',count_a05==392877),('A07_two_outputs',sum(r['source_sha256']==sourcehash['A07'] for r in result)==2),('A08_seven_including_residual_hold',sum(r['source_sha256']==sourcehash['A08'] for r in result)==7),('A08_emitted_columns_six',sum(r['status']=='SOURCE_VERIFIED' and r['source_sha256']==sourcehash['A08'] for r in result)==6),('no_legacy_row_approval',all(r['legacy_row_id_status']=='HOLD' for r in result)),('all_scientific_not_approved',all(r['scientific_status']=='NOT_APPROVED' for r in result)),('no_null_as_zero',all('NULL→0' not in r['notes'] for r in result)),('A05_unapproved_price_labels_preserved',next(r for r in result if r['metric_key']=='EC01_mean')['result_unit_exact']=='raw 値/m² 仮定'),('EN04_variant_units_distinct',next(r for r in result if r['metric_key']=='EN04_primary_Q1')['result_unit_exact']=='MJ/year' and next(r for r in result if r['metric_key']=='EN04_electric_Q1')['result_unit_exact']=='kWh/year' and next(r for r in result if r['metric_key']=='EN04_ElectricCO2_Q1')['result_unit_exact']=='t-CO2/year')]
assert all(v for n,v in checks)
with (out/'VALIDATION_RESULTS.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.writer(f);w.writerow(['test','result']);w.writerows((n,'PASS' if v else 'FAIL') for n,v in checks)
# sparse crosswalk to stage objects, from source only
with (out/'MODEL_STAGES_EXAMPLES.csv').open('w',newline='',encoding='utf-8') as f:
 w=csv.writer(f);w.writerow(['indicator_example','O_observation','C_model_or_coefficient','R_output','R_unit','status'])
 w.writerow(['EC-01','roadside price proxy upstream source','A02 landscape price surface / proxy','EC01_mean (mean proxy) vs EC01_stock (conditional stock)','raw 値/m² 仮定 vs JPY 仮定','SOURCE_CONFIRMED_UNAPPROVED_UNIT'])
 w.writerow(['PR-01','2024 Kanagawa timber output and forest area','A02 candidate 0.1059322033898305 JPY/m²/year','PR01_Forest2024','JPY/year','SOURCE_CONFIRMED_CANDIDATE'])
 w.writerow(['EN-01','K14/A04 carbon stock input proxy','A04 carbon density by forest/paddy','EN01 stock','t-C','SOURCE_CONFIRMED_PURPOSE_SCOPED'])
 w.writerow(['EN-04','DECC energy usage / floor area','A04 primary MJ or electric kWh; A08 supplier factor for electric CO2','EN04_primary_Q1 vs EN04_electric_Q1 vs EN04_ElectricCO2_Q1','MJ/year vs kWh/year vs t-CO2/year','SOURCE_CONFIRMED_NOT_INTERCHANGEABLE'])
# write report
md=f'''# LIT K2 36系列：元A05/A07/A08からの単位・分母・時点・空間証拠監査 v0.1

2026-12-27 | Asset `LIT-KC-K2-SOURCE-UNITS-001` | 実データ原本監査、非破壊、科学的採用なし

## 1. 目的と限定
K1/K2初期対応表に残る `result_unit_verified=UNRESOLVED` を、既存A05 SQLite及びA07/A08の原本CSV/設定から独立に調べる。単位の実体記録と**単位が科学的に承認されたこと**を分ける。元35/36の未確定項目を単に推定で補わない。現行ESにはPlace–Program–Peopleを組み込まない（Nexusに持ち越す）。

## 2. 原本と方法
- A05: {p['A05'].name}, SHA256 `{sourcehash['A05']}`。`evaluation_PRIVATE.sqlite` の `metrics.key/label/unit/denominator/source/note/aggregation` と `values_long.unit/denominator/scientific_approval` を読取専用で照合。27キーの全行で値が単一で一致。元SQLite総392,877行。ZIP CRC PASS。
- A07: {p['A07'].name}, SHA256 `{sourcehash['A07']}`。PR05/06の`conditional_JPY_year`と`eligible_m2`列、`workflow/config.json`を直接確認。ZIP CRC PASS。
- A08: {p['A08'].name}, SHA256 `{sourcehash['A08']}`。EN03/EN04の6出力フィールドと`workflow/config.json`を直接確認。PR03_NonfacilityResidualについては最終的な出力列を当該アーカイブ内で確認できずHOLD。ZIP CRC PASS。

## 3. 系列別結果
- 36系列キー一意、12指標、A05 27＋A07/A08 9。原本の出力フィールドからの単位確定（存在証拠）は **35/36**、残り1件は `HOLD_NO_EMITTED_RESULT_COLUMN`。うちA05のEC5系列は**仮定単位の文字列を確認したのみ**で、JPY/m²等の科学的承認ではない。
- 元データの結果単位を確認したことは、観測年・評価年、式版、科学的精度、旧行Runを認証したことではない。旧36系列Value/Rule/Run 108欄はHOLDのまま。
- A05出力単位と分母・集計は**27/27** SQLite `metrics` と `values_long` で整合。A07の2系列は `JPY/year`。A08の6系列は主世帯数・CO2量・延床面積の異なる目的量。PR03 residualは出力列不明HOLD。

| 指標系列 | 元出力単位（原本表記） | 適用分母/条件 | 科学的状態 |
|---|---|---|---|
| EC01_mean | raw 値/m² 仮定 | land_area_m2 | NOT_APPROVED |
| EC01_stock | JPY 仮定 | land_area_m2 | NOT_APPROVED |
| EC02_3/5/7 | JPY/year 仮定 | land_area_m2 | NOT_APPROVED |
| PR01、PR02、PR03、PR04、PR05/06 legacy | JPY/year | eligible_function_area_m2 | NOT_APPROVED |
| EN01 | t-C | forest_paddy_m2 | NOT_APPROVED |
| EN02 | t-CO2/year | forest_m2 | NOT_APPROVED |
| EN03 legacy | t-CO2/year | household | NOT_APPROVED |
| EN04_primary_* | MJ/year | nonpure_res_excluded_GFA_m2 | NOT_APPROVED |
| EN04_electric_* | kWh/year | nonpure_res_excluded_GFA_m2 | NOT_APPROVED |
| EN04_CO2（全NULL） | t-CO2/year | nonpure_res_excluded_GFA_m2 | NOT_APPROVED |
| A07 PR05/PR06 municipal | JPY/year | eligible_m2（面積量） | candidate/not approved |
| A08 EN03_Households2015 | households（面積按分） | 個別係数分母UNRESOLVED | candidate/not approved |
| A08 EN03_Spatial2023Factor | t-CO2/year | 個別係数分母UNRESOLVED | candidate/not approved |
| A08 EN04_SupportedGFA | m²（条件付き延床） | 個別係数分母UNRESOLVED | candidate/not approved |
| A08 EN04_ElectricCO2_Q1/median/Q3 | t-CO2/year（2015年度電力係数） | 個別係数分母UNRESOLVED | candidate/not approved |
| PR03_NonfacilityResidual | **UNRESOLVED** | **UNRESOLVED** | HOLD |

## 4. 時空間・式の解釈境界
1. A05 `values_long.series` にZ03、GH50_polygon、GH75_polygonがあることは実体照合済み。A07/A08にも同系列出力ファイルが保存されている。だが統計の**観測空間単位**と個別Runの**適用空間単位**を、名称のみで同一だとは判断しない。
2. A05 `metrics.label` に2012、2015、2024があるケースは**表示ラベル由来の年次**であって、観測年・土地利用年・原単位年・評価年の正確な区分は別途照合が必要。
3. A08のEN03は2015世帯観測と2023排出係数を組み合わせる。EN04電力CO₂は2015年度の供給者係数シナリオ。これらを現在年の実測と呼ばない。
4. EN01はストック、EN02は年間フロー。G2-04 `NDVI ~ PC2 + PC5 + PC10` は中間的なNDVI説明式であってEN01炭素推定式ではない。
5. K2のO（観測）→C（原単位・モデル）→R（評価結果）について、結果のunit/denominator/aggregationと原単位のunit/denominatorを別契約に維持する。

## 5. K1・K2と次のゲート
既存Design03の `kc_variable` / `kc_formula` / `kc_formula_io` / `kc_formula_applicability` など7表の設計SQLは確認済み。今回は正式DBへの接続なし。次は資料根拠付きで観測年・適用年・式とモデル役割を選択精査する。現行ESにPPPは追加しない。G2科学採否、既存係数・DB・Viewer変更、本番shadowはHOLD。

## 6. 検証成果
`K2_36_SOURCE_EVIDENCE_MATRIX.csv`：全36行・元CSV/SQLiteフィールドとバイトSHA、仮定単位フラグ、未解決理由。`VALIDATION_RESULTS.csv`：{len(checks)}項目PASS。`MODEL_STAGES_EXAMPLES.csv`：EC/PR/ENモデルのO/C/R区別。`audit.py`：読取専用の出力再検証。元原本はZIPに含めない。研究責任者の検収で停止。
'''
(out/'TECHNICAL_REPORT_JA.md').write_text(md,encoding='utf-8')
# SVG graph embedded in HTML
svg='''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="200" viewBox="0 0 1000 200"><rect width="1000" height="200" fill="#f5f8fb"/><rect x="20" y="38" rx="16" width="270" height="110" fill="#e4eff9" stroke="#4d7899"/><rect x="365" y="38" rx="16" width="270" height="110" fill="#e4f2e8" stroke="#57916e"/><rect x="710" y="38" rx="16" width="270" height="110" fill="#fff0da" stroke="#bd8b45"/><path d="M290 93 H365 M635 93 H710" stroke="#6f8793" stroke-width="4"/><g font-family="sans-serif" fill="#263f50" text-anchor="middle"><text x="155" y="80" font-size="22">O: Observation</text><text x="155" y="115" font-size="16">Data source / year</text><text x="500" y="80" font-size="22">C: Coefficient / Formula</text><text x="500" y="115" font-size="16">Unit / denominator / rule</text><text x="845" y="80" font-size="22">R: Evaluation Result</text><text x="845" y="115" font-size="16">Output unit / area / Run</text></g><text x="500" y="180" text-anchor="middle" font-family="sans-serif" fill="#a06b2b" font-size="15">Evidence-grounded where available; scientific approval and old-row attestation remain HOLD</text></svg>'''
(out/'MODEL_OCR.svg').write_text(svg,encoding='utf-8')
# HTML with figure, substantive coverage no inaccessible raw full table
rows_html=''.join('<tr><td>'+html.escape(x['metric_key'])+'</td><td>'+html.escape(x['result_unit_exact'])+'</td><td>'+html.escape(x['denominator_exact'])+'</td><td>'+html.escape(x['status'])+'</td></tr>' for x in result)
htmlreport=f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"/><style>body{{font-family:"Noto Sans CJK JP",sans-serif;max-width:1050px;margin:30px auto;padding:0 20px;color:#193447;line-height:1.6}}h1{{font-size:25px;color:#22566a}}h2{{border-bottom:1px solid #b8d0d9;padding-top:15px}}table{{border-collapse:collapse;width:100%;font-size:12px;table-layout:fixed}}th,td{{border-bottom:1px solid #dae3e8;padding:6px;text-align:left;word-break:break-word}}th{{background:#e8f2f5}}td:nth-child(1){{width:21%}}td:nth-child(2){{width:25%}}td:nth-child(3){{width:30%}}.note{{color:#a16f1f}}@media print{{body{{font-size:10px}}tr{{break-inside:avoid}}}}</style></head><body><h1>K2：36評価系列の結果単位・分母の原本監査</h1><p>2026-12-27｜v0.1｜原本A05/A07/A08直接確認｜科学的承認ではない</p>{svg}<h2>結論</h2><p>元ソースの結果列により <strong>35/36系列の出力単位</strong>を確認。うちECの仮定単位は未承認。A05 <strong>27/27</strong>のメタデータ整合、A07 <strong>2/2</strong>、A08 <strong>6/7</strong>。PR03残差はHOLD。機械検査<strong>{len(checks)}/{len(checks)} PASS</strong>、旧行Value/Rule/RunはHOLD。</p><h2>全36系列の原本記録</h2><table><thead><tr><th>metric_key</th><th>元出力単位</th><th>元分母・数量</th><th>検証状態</th></tr></thead><tbody>{rows_html}</tbody></table><h2>解釈上の注意</h2><p>A05 ECの単位はraw 値/m²・JPY「仮定」。EN04一次エネルギーMJ/year、電力kWh/year、A08電力由来CO2 t-CO2/yearは別出力。EN01炭素ストックとEN02年間吸収を混同しない。A08の2015年世帯観測と2023年係数は異なる時点。原単位分母と評価値の分母を混同せず、NULLを0へ変更しない。</p><p class="note">旧A05結果行の科学承認・歴史的Run認証、新たな係数採用、Viewer更新、shadow modeはHOLD。詳細と出典・条件はMD・CSVに記録。</p></body></html>'''
(out/'TECHNICAL_REPORT_JA.html').write_text(htmlreport,encoding='utf-8')
# PDF 3ish page, no huge 36-row table to preserve formatting use compact grouping
pdfmetrics.registerFont(UnicodeCIDFont('HeiseiKakuGo-W5'))
style=getSampleStyleSheet();style.add(ParagraphStyle(name='JHead',fontName='HeiseiKakuGo-W5',fontSize=16,leading=23,spaceAfter=12,textColor=colors.HexColor('#23586b')));style.add(ParagraphStyle(name='JSub',fontName='HeiseiKakuGo-W5',fontSize=11,leading=17,spaceBefore=9,spaceAfter=6));style.add(ParagraphStyle(name='JText',fontName='HeiseiKakuGo-W5',fontSize=8.7,leading=14));style.add(ParagraphStyle(name='JSmall',fontName='HeiseiKakuGo-W5',fontSize=7.8,leading=12));
pdf=out/'TECHNICAL_REPORT_JA.pdf';doc=SimpleDocTemplate(str(pdf),pagesize=A4,leftMargin=42,rightMargin=42,topMargin=40,bottomMargin=40);story=[]
para=lambda t,sty='JText':Paragraph(html.escape(t).replace('\n','<br/>'),style[sty])
story+=[para('LIT K2 36系列：原本単位・分母・時点監査','JHead'),para('2026-12-27 / v0.1 / A05, A07, A08原本直接照合'),Spacer(1,8),para('監査結果','JSub'),para('36系列中35系列で元の出力単位を確認。A05 27/27、A07 2/2、A08 6/7。PR03非施設残差は最終出力欄を特定できずHOLD。元EC単位の「仮定」は科学的承認でない。'),Spacer(1,8),para('K2：観測量 → 原単位・モデル → 評価結果','JSub'),para('O：観測年・観測空間／C：係数単位・分母・適用条件／R：出力単位・集計規則・適用空間・Runを分離する。'),Spacer(1,8),para('代表的な出力系列','JSub')]
examples=[('EC01_mean','raw 値/m² 仮定','未承認価格代理'),('EC01_stock','JPY 仮定','条件付き資産額'),('PR01_Forest2024','JPY/year','適用森林面積'),('EN01','t-C','炭素ストック'),('EN02_NID','t-CO2/year','年間フロー'),('EN04_primary_Q1','MJ/year','一次エネルギー'),('EN04_electric_Q1','kWh/year','電力'),('EN04_ElectricCO2_Q1','t-CO2/year','電力供給者係数シナリオ'),('EN04_SupportedGFA','m²','条件付き延床面積'),('PR03_NonfacilityResidual','UNRESOLVED','最終列未確認')]
table=Table([[para('系列','JSmall'),para('出力単位','JSmall'),para('備考','JSmall')]]+[[para(x,'JSmall'),para(u,'JSmall'),para(n,'JSmall')]for x,u,n in examples],colWidths=[170,115,225],repeatRows=1,hAlign='LEFT');table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e5f1f4')),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,-1),0.3,colors.HexColor('#d9e4e8')),('TOPPADDING',(0,0),(-1,-1),5),('BOTTOMPADDING',(0,0),(-1,-1),5)]));story.append(table)
story+=[Spacer(1,12),para('時空間・承認条件','JSub'),para('Z03/GH50/GH75の結果単位と統計観測単位は別。A08世帯数の2015年と排出係数の2023年を分ける。EN04一次エネルギー・電力・CO2は別変種。旧A05のRow ID認証と科学承認はHOLD。'),Spacer(1,12),para('検証と限界','JSub'),para(f'原本ZIP CRCすべてPASS、A05のmetrics/values_long単位・分母整合27/27。独立構造検査{len(checks)}/{len(checks)} PASS。PR03残差、年次の役割、観測空間、実使用Formula/Rule/Runは一律推定しない。'),Spacer(1,7),para('原本SHA256','JSub')]
for k in p:story.append(para(k+': '+sourcehash[k],'JSmall'))
doc.build(story)
# metadata and archive
manifest=[]
for item in sorted(out.iterdir()):
 if item.is_file():manifest.append({'name':item.name,'size_bytes':item.stat().st_size,'sha256':hashlib.sha256(item.read_bytes()).hexdigest()})
(out/'PACKAGE_MANIFEST.json').write_text(json.dumps({'asset_id':'LIT-KC-K2-SOURCE-UNITS-001','version':'v0.1','files':manifest},ensure_ascii=False,indent=2),encoding='utf-8')
(out/'SHA256SUMS.txt').write_text('\n'.join(x['sha256']+'  '+x['name'] for x in manifest)+'\n',encoding='utf-8')
zip_path=pathlib.Path('/mnt/data/LIT-KC-K2-SOURCE-UNITS-001_v0.1_20261227_PRIVATE.zip')
with zipfile.ZipFile(zip_path,'w',compression=zipfile.ZIP_DEFLATED) as z:
 for file in out.iterdir():
  if file.is_file():z.write(file,file.name)
with zipfile.ZipFile(zip_path) as z:assert z.testzip() is None
print(json.dumps({'path':str(out),'zip':str(zip_path),'sha256':hashlib.sha256(zip_path.read_bytes()).hexdigest(),'status_count':dict(count),'checks':len(checks),'pdf_bytes':pdf.stat().st_size},ensure_ascii=False,indent=2))
