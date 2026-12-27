#!/usr/bin/env python3
from pathlib import Path
import csv,html,json,hashlib,datetime,zipfile,os,io
from xml.sax.saxutils import escape
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
D=Path('/mnt/data/k1k2_v02')
def load(name):
 with (D/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
rows=load('K2_36_SERIES_INTEGRATED_MATRIX.csv');tests=load('VALIDATION_RESULTS.csv');deltas=load('A04_10_SERIES_PROOF_DELTA.csv');decisions=load('OPEN_DECISIONS.csv');walks=load('MODEL_WALKTHROUGHS_EC_PR_EN.csv');k1=load('K1_ES_CONCEPT_RELATION_REVIEW.csv')
source=[{'title':'K1K2初期統合','id':'LIT-KC-K1K2-INTEGRATED-001','reference':'LIT-KC/K1K2_Integration/Agent_v0.1'},{'title':'結果単位・分母','id':'LIT-KC-K2-SOURCE-UNITS-001','reference':'K2_Source_Units_v0.1'},{'title':'時空間','id':'LIT-KC-K2-TEMPORAL-SPATIAL-001','reference':'K2_Temporal_Spatial_v0.1'},{'title':'Formula','id':'LIT-KC-K2-FORMULA-OCR-001','reference':'K2_Formula_OCR_v0.1'},{'title':'A04直接検証','id':'LIT-KC-K2-A04-UPSTREAM-001','reference':'K2_A04_Upstream_v0.1'}]
md='''# LIT Knowledge Core — K1/K2統合検収候補 v0.2

**2026年12月27日｜資産 LIT-KC-K1K2-CONSOLIDATION-002｜研究責任者検収用｜未承認**

## 1. 目的・到達点
旧K1/K2設計v0.1と、その後のK2単位・時空間・Formula・A04直接監査を既存原本のまま統合した。12指標・36系列・既存キー・歴史的HOLDを保持し、研究責任者が意味論と評価モデルを採否判断できる証拠・例外一覧を作成する。**正式Knowledge Core・原単位DB・A02/A03/A04/A05/A07/A08・Viewerは変更していない。K3/K4は未着手、shadowはNO-GO。**

## 2. ソースと監査方法
5つの既存成果ZIPを接続済みGoogle Driveから直接取得、SHA256を実バイトから計算、各ZIP CRC PASSを確認した。元のCSV（全36キー）を読み、キー・ソース群・指標IDの一致を検査。追加A04は元の独立監査結果（10系列×14,551行=145,510行PASS）を**再利用**し、旧GIS/SQLite行値の再計算は行っていない。K1 v0.1のPPP関連候補は将来Nexusへの参照として残し、現行ESの意味モデルから除外する。

## 3. 定量的結果
- 統合36系列（A05 27、A07/A08 9）、12指標、キー重複0。
- 原本から結果単位の表記確認35/36。**PR03_NonfacilityResidual**は最終結果が出力されておらずHOLD。
- A04の10系列を最新の上流コード・保存結果照合として登録。元のFormulaクロスウォークの「A04未照合」は監査時点の証拠レベルとして保持し、v0.2の最新根拠を別列に記録。
- A04 EN04_CO2は全14,551行NULLを維持。**NULL≠0**。
- 36系列の評価年は、保存ラベルだけで歴史的な個別Run対象年を認証できないためUNRESOLVED。
- 36系列 × Value/Rule/Runの**108欄はHOLD**。PR01旧数値2,622行はROW_TRACE_CANDIDATE、歴史的ROW_VERIFIED=0。新規PR01 34セルRunの行証拠技術PASSは旧Runへ割当てない。
- 今回新たに実行した18項目の構造・保護テストは**18/18 PASS**。テストは科学的妥当性や歴史的Runの真正性を測定しない。

## 4. K1意味構造
LandscapeClass・LandUse・SpatialUnit・Facility・Function・Observation・Indicator・Value・Rule・Formula・Parameter・ExecutionRun・Result・Evidence・Claim・Decisionなどを既存v0.1候補とクロスウォークした。新しいエッジや概念の正式採否は未承認。

**研究責任者既決のスコープ**：現行LIT-ESにPlace–Program–Peopleを組み込まない。一般的なPlace/People/Program候補は将来FEW Nexusへの参照として履歴保全する。景観区分≠土地利用≠施設≠機能であり、空間単位は現行ESでも必要。

## 5. K2 Model Matrix：O（観測）→C（原単位・式）→R（結果）
統合表 `K2_36_SERIES_INTEGRATED_MATRIX.csv` は既存指標・系列IDを主キーとして、単位、分母、集約、観測年、原単位参照年、土地利用年、景観年、評価年、観測空間・適用空間、上流Formula、証拠確度、旧行Value/Rule/Run状態を個別に管理する。競合した確定単位表記は0件だが、未認証の年・空間条件はHOLDのまま。

### EC/PR/EN代表3経路
'''
for w in walks:md+=f"- **{w['metric_key']}**：O＝{w['O']}。C＝{w['C']}。R＝{w['R']}。根拠＝{w['Evidence']}。判定＝{w['Decision']}。\n"
md+='''
## 6. A04環境性の増分更新
元の K2_Formula_OCR_v0.1 の10系列の証拠レベルを上書きせず、別列 current_formula_proof_level と差分表にA04実コード及び保存結果照合を追記した。EN01はt-Cストック、EN02はt-CO₂/yearのフロー。EN04の一次エネルギーMJ/year、電力kWh/year、未算定全燃料CO₂を区別。A04→A05の**145,510/145,510比較PASSは既往監査結果の引用**であり、今回再実行した処理ではない。

## 7. 検証・未解決・研究責任者判断
- 構造18項目 PASS：36キー・12指標・27+9、単位35/36、A04十系列・14,551×10、NULL、108旧ID、年次36HOLD、PPP非導入、EC仮定、stock/flow、G2-04 NDVI中間変数の維持、非本番、ZIP CRC。
- **科学的採用は別ゲート**。G2-04の NDVI ~ PC2 + PC5 + PC10 はNDVIを中間目的変数とする検証でありEN01炭素密度の最終式ではない。指標別に目的変数・説明変数・関数形・適用条件を設計する。
- **未解決**：PR03残差出力、旧36系列の歴史的Value/Rule/Run、36系列個別正式評価年、元原単位の独立科学精度、K1候補関係の正式採用、K3/K4開始可否。

## 8. 保存・復元・停止
成果：K1概念/関係審査CSV、K2統合36系列表、A04増分差分、5原本SHA、EC/PR/EN経路、10項目の未解決判断、18検査ログ、入力ソース/出力manifest、図版SVG、HTML、PDF、実行スクリプト。全入力はDriveの既存保存先から取得し、今回のパッケージは原本ZIP自体を含まない。検証用スクリプトの再実行では**新規統合物のみ**を更新する。研究責任者の統合設計・意味論ゲートで停止し、既存DB/Viewer/原単位値を変更しない。
'''
md=md.replace('\x1c','`').replace('\x1d','`')
(D/'TECHNICAL_REPORT_JA.md').write_text(md,encoding='utf-8')
walkmd='# EC / PR / EN O→C→R・根拠・判断の3経路\n\n'
for w in walks:
 walkmd+=f"## {w['metric_key']}\nO（観測）：{w['O']}\n\nC（原単位・式）：{w['C']}\n\nR（結果）：{w['R']}\n\nEvidence：{w['Evidence']}\n\nDecision：{w['Decision']}\n\n"
(D/'MODEL_WALKTHROUGHS_EC_PR_EN.md').write_text(walkmd,encoding='utf-8')
# Figure is original to this report; no GIS map fabricated.
svg='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 980 225" role="img" aria-label="K1からK2へ、A04増分と検収ゲートの系譜">
<style>text{font-family:'Noto Sans CJK JP',sans-serif;fill:#21394a}.b{fill:#eaf2f5;stroke:#79a5b9;stroke-width:2}.g{fill:#e6f4ed;stroke:#389b70;stroke-width:2}.h{fill:#fff2e0;stroke:#bd9154;stroke-width:2}.ar{stroke:#617d89;stroke-width:3;fill:none}</style>
<rect class="b" x="10" y="44" width="195" height="114" rx="12"/><text x="108" y="78" text-anchor="middle" font-size="19">K1 意味構造</text><text x="108" y="108" text-anchor="middle" font-size="15">現行ESのみ</text><text x="108" y="137" text-anchor="middle" font-size="14">PPPを保留</text>
<path class="ar" d="M210 100H250"/><path d="M250 100l-11 -7v14z" fill="#617d89"/>
<rect class="g" x="260" y="44" width="215" height="114" rx="12"/><text x="367" y="78" text-anchor="middle" font-size="19">K2 36系列</text><text x="367" y="108" text-anchor="middle" font-size="15">単位・時間・Formula</text><text x="367" y="137" text-anchor="middle" font-size="14">18/18構造検査</text>
<path class="ar" d="M480 100H515"/><path d="M515 100l-11 -7v14z" fill="#617d89"/>
<rect class="g" x="525" y="44" width="205" height="114" rx="12"/><text x="628" y="78" text-anchor="middle" font-size="18">A04増分</text><text x="628" y="108" text-anchor="middle" font-size="15">10系列・145,510行</text><text x="628" y="137" text-anchor="middle" font-size="14">既往照合PASS</text>
<path class="ar" d="M735 100H770"/><path d="M770 100l-11 -7v14z" fill="#617d89"/>
<rect class="h" x="780" y="44" width="192" height="114" rx="12"/><text x="876" y="78" text-anchor="middle" font-size="17">研究責任者ゲート</text><text x="876" y="108" text-anchor="middle" font-size="15">意味・科学採否</text><text x="876" y="137" text-anchor="middle" font-size="14">HOLD</text>
<text x="490" y="197" text-anchor="middle" font-size="15">既存DB・原単位DB・Viewerは変更なし / K3・K4は未着手</text>
</svg>'''
(D/'K1K2_CONSOLIDATION_DIAGRAM.svg').write_text(svg,encoding='utf-8')
# Independent detailed HTML with embedded SVG figure and scrollable 36-row review.
def h(x):return html.escape(str(x or ''))
rows_html=''.join('<tr>'+''.join(f'<td>{h(r[col])}</td>' for col in ['metric_key','indicator_id','result_unit_saved','evaluation_year','prior_formula_proof_level','current_formula_proof_level','scientific_approval'])+'</tr>' for r in rows)
checkhtml=''.join(f'<tr><td>{h(t["test_id"])}</td><td>{h(t["name"])}</td><td>{h(t["result"])}</td></tr>' for t in tests)
openhtml=''.join(f'<tr><td>{h(d["decision_id"])}</td><td>{h(d["topic"])}</td><td>{h(d["status"])}</td></tr>' for d in decisions)
htmlcontent=f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><title>LIT K1/K2統合 v0.2 技術報告</title><style>body{{font-family:"Noto Sans CJK JP",sans-serif;max-width:1060px;margin:38px auto;padding:0 24px;line-height:1.65;color:#243c4e}}h1{{font-size:26px}}h2{{font-size:19px;border-bottom:1px solid #b8ced7;padding-top:20px}}table{{border-collapse:collapse;width:100%;font-size:11px;table-layout:fixed}}th,td{{border-bottom:1px solid #d4e0e5;padding:7px;overflow-wrap:anywhere;text-align:left}}th{{background:#eaf2f6}}.num{{text-align:right;font-variant-numeric:tabular-nums}}.tag{{border-radius:6px;background:#e7f4ec;color:#176340;padding:3px 9px;font-weight:bold}}.hold{{background:#fff0d8;color:#885a23}}.table-scroller{{overflow-x:auto}}.wide{{min-width:1030px}}small{{color:#687989}}.meta{{color:#587285}}svg{{width:100%;height:auto}}</style></head><body>
<p class="meta">2026-12-27 ｜ LIT Knowledge Core ｜LIT-KC-K1K2-CONSOLIDATION-002 v0.2</p><h1>K1/K2統合設計：検収候補報告</h1><p><span class="tag">18 / 18構造試験 PASS</span> <span class="tag hold">意味論・科学採否 HOLD</span></p>{svg}
<h2>研究上の目的と結論</h2><p>既存K1/K2初期統合と、単位・時空間・Formula・A04上流という4つの原本監査を一枚の36系列Model Matrixへ統合。既存キー、値、版を保持し、欠落を推定補完しない。既存A04直接監査は10系列・145,510比較行一致。本工程はそれを再利用して証拠区分を更新した（再計算ではない）。</p>
<h2>技術検収結果</h2><p>36系列＝A05 27＋A07/A08 9、12指標。結果単位保存表記35/36、PR03_NonfacilityResidual未出力。A04十系列を直接上流根拠へ移動。単位表記衝突0、旧Value/Rule/Run 108欄HOLD、旧個別評価年36欄UNRESOLVED、K3・K4未着手。</p>
<h2>O→C→RとEvidence→Decision</h2><div class="table-scroller"><table><tr><th>系列</th><th>観測 O</th><th>原単位・式 C</th><th>結果 R</th><th>判断</th></tr>{''.join('<tr>'+''.join('<td>'+h(w[f])+'</td>' for f in ['metric_key','O','C','R','Decision'])+'</tr>' for w in walks)}</table></div>
<h2>36系列Model Matrixの主要列</h2><div class="table-scroller"><table class="wide"><thead><tr><th>系列</th><th>指標</th><th>結果単位</th><th>旧評価年</th><th>旧Formula根拠</th><th>最新Formula根拠</th><th>承認</th></tr></thead><tbody>{rows_html}</tbody></table></div>
<h2>18項目の自動検査</h2><table><tr><th>試験</th><th>検査内容</th><th>結果</th></tr>{checkhtml}</table>
<h2>研究責任者へ残す判断</h2><table><tr><th>ID</th><th>論点</th><th>状態</th></tr>{openhtml}</table>
<h2>学術的な検証限界</h2><p>確認されたのは原本の保存表記、コード/CSV来歴と構造整合。G2-04 NDVI回帰はNDVIを中間目的変数とするもので炭素密度の最終式ではない。EN01ストックt-C、EN02フローt-CO₂/year、EN04電力・一次エネルギーを区別。NULLをゼロ化しない。現行ESにPlace–Program–Peopleを導入しない。旧A05行レシート108欄HOLD、実Runの証明とは区別。科学的承認HOLD、shadow NO-GO。</p>
<h2>監査・復元</h2><p>関連ZIP 5件をGoogle Driveから元バイトで取得し、全ZIP CRC PASS。統合生成・検査コードは同梱。元原本は新規ZIPに含めず、各入力ZIPのSHA256と保存元をINPUT_ARCHIVE_SHA256.jsonに記録。出力のPACKAGE_MANIFEST・SHA256SUMSと再取得を保存検収条件とする。</p>
</body></html>'''
(D/'TECHNICAL_REPORT_JA.html').write_text(htmlcontent,encoding='utf-8')
# Generate A4 PDF, precise Japanese CID font and tables compressed.
pdfmetrics.registerFont(UnicodeCIDFont('HeiseiKakuGo-W5'))
PDF=D/'TECHNICAL_REPORT_JA.pdf';c=canvas.Canvas(str(PDF),pagesize=A4); W,H=A4; Y=H-54
font='HeiseiKakuGo-W5'
def text_line(s,fs=10,space=16):
 global Y
 s=str(s)
 if Y<57: c.showPage();Y=H-52
 c.setFillColor(HexColor('#24394b'));c.setFont(font,fs);c.drawString(48,Y,s[:94]);Y-=space

def heading(s):
 global Y
 Y-=8;text_line(s,13,23)
 c.setStrokeColor(HexColor('#b7cbd3'));c.line(48,Y+10,W-50,Y+10)
def wrap(s,maxlen=59):
 a=[];line=''
 for ch in s:
  line+=ch
  if len(line)>=maxlen:a.append(line);line=''
 if line:a.append(line)
 return a
c.setTitle('LIT K1/K2 Consolidation v0.2 Acceptance Report')
text_line('LIT Knowledge Core / Phase3 / 2026-12-27',10,25);text_line('K1/K2 統合設計・検収候補 v0.2',19,30)
text_line('既存成果の再利用により 36系列と K1意味契約を統合',11,25)
# Compact original vector evidence-flow figure in the PDF.
for i,(lab,fill) in enumerate([('K1 意味契約','#e9f3f8'),('K2 36系列','#e8f4ed'),('A04 10系列','#e8f4ed'),('研究者検収','#fff1df')]):
 x=48+i*128
 c.setFillColor(HexColor(fill));c.setStrokeColor(HexColor('#a9c0ca'));c.roundRect(x,Y-42,113,40,7,stroke=1,fill=1)
 c.setFillColor(HexColor('#253f50'));c.setFont(font,9);c.drawCentredString(x+56,Y-27,lab)
 if i<3:
  c.setStrokeColor(HexColor('#647d8a'));c.line(x+115,Y-22,x+128,Y-22)
Y-=58

heading('1. 到達点')
for s in ['12指標・36系列（A05 27、A07/A08 9）のキー一致と保存系譜を再照合', '結果単位保存表記 35/36、PR03残差結果は未出力HOLD', 'A04上流10系列・145,510/145,510行照合は既往監査を参照して反映', '18/18構造テストPASS。旧行Value/Rule/Run 108欄はHOLD。', '正式DB・原単位DB・Viewer変更なし。K3/K4未着手、shadow NO-GO。']:text_line('・'+s,9,20)
heading('2. 5つの原本成果ZIP（CRC PASS）')
for a in json.loads((D/'INPUT_ARCHIVE_SHA256.json').read_text()):
 text_line('・'+a['file'].replace('LIT-KC-','')[:57]+' ('+str(a['members'])+' files)',8.1,16)
heading('3. 既存証拠の関係')
for s in ['K1: 現行ESの意味契約。Place–Program–Peopleは将来Nexusへ保留。','K2: 結果単位、分母、年次、観測空間と適用空間、Formulaを分離。','A04: 旧Formula監査のHOLDから直接上流コード・保存結果照合へ増分。','HOLD: 科学的採否・旧Run認証・個別正式評価年・K3/K4移行。']:text_line('・'+s,9.1,19)
c.showPage();Y=H-50
heading('4. 代表モデル')
for w in walks:
 text_line(w['metric_key'],11,20)
 for field in ('O','C','R','Decision'):
  for part in wrap(field+': '+w[field],61):text_line('  '+part,8.6,15)
c.showPage();Y=H-50
heading('5. A04増分（10系列）')
text_line('metric_key                             数値         NULL         旧結果行差分',9,18)
with (D/'A04_10_SERIES_PROOF_DELTA.csv').open(encoding='utf-8-sig') as f:delta={r['metric_key']:r for r in csv.DictReader(f)}
with zipfile.ZipFile(next(Path('/mnt/data/k1k2_sources').glob('*A04-UPSTREAM*.zip'))) as z:
 a04=list(csv.DictReader(io.StringIO(z.read('A04_A05_TEN_SERIES_RECONCILIATION.csv').decode('utf-8-sig'))))
for row in a04:
 text_line(f"{row['metric_key']:<35} {int(row['a05_numeric_rows']):>5}       {int(row['a05_null_rows']):>5}             {row['difference_count']}",8.3,17)
heading('6. 自動検査結果（18/18 PASS）')
for t in tests:text_line(t['test_id']+'  '+t['name']+'  ['+t['result']+']',8.3,16)
c.showPage();Y=H-48
heading('7. 未解決と人間判断')
for d in decisions:
 text_line(d['decision_id']+'　'+d['topic']+'　['+d['status']+']',8.5,18)
heading('8. 独立性と停止条件')
for s in ['・この成果は既存監査結果の統合でありGIS再計算ではない。','・G2-04 NDVI ~ PC2+PC5+PC10はNDVI中間観測の検証。','・EN01炭素密度の最終Formulaや科学的精度の承認ではない。','・旧A05へ新規Run IDを後付けせず、NULLはゼロ化しない。','・研究責任者によるK1/K2意味論・評価モデル検収で停止。']:
 text_line(s,9.4,21)
heading('9. 保存物と復元契約')
for s in ['K2_36_SERIES_INTEGRATED_MATRIX.csv / K1_ES_CONCEPT_RELATION_REVIEW.csv', 'A04_10_SERIES_PROOF_DELTA.csv / SOURCE_AND_EVIDENCE_DELTA.csv', 'OPEN_DECISIONS.csv / VALIDATION_RESULTS.csv / AUDIT_SUMMARY.json', 'build_and_validate.py / TECHNICAL_REPORT_JA.html / 図版SVG', 'PACKAGE_MANIFEST.json / SHA256SUMS.txt / private ZIP']:
 for part in wrap(s,65):text_line('・'+part,8.9,18)
c.save()
print('report bytes',PDF.stat().st_size)
