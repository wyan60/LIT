from pathlib import Path
import hashlib,json,base64,html
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Image,Table,TableStyle
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.colors import HexColor,white
from reportlab.lib.pagesizes import A4
import cairosvg
P=Path(__file__).parent; data=json.loads((P/'TEST_RESULTS.json').read_text()); n=data['count']
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="440" viewBox="0 0 1200 440"><style>text{{font-family:'Noto Sans CJK JP','Noto Sans JP',sans-serif;fill:#263e52}}.h{{font-size:29px;font-weight:700}}.m{{font-size:19px}}.s{{font-size:15px}}.success{{fill:#1e6548}}.warn{{fill:#97521d}}</style><rect width="1200" height="440" fill="#f5f8fb" rx="18"/><text x="40" y="50" class="h">Design_12　実行証拠の発生・再演算・検収境界</text>
<rect x="30" y="99" width="252" height="205" fill="#e3eef9" stroke="#9db9d1" rx="12"/><text x="50" y="140" class="h">ID参照</text><text x="50" y="178" class="m">Design_07 実ブリッジ</text><text x="50" y="211" class="m">547件 / SHA照合</text><text x="50" y="267" class="s success">存在確認済み</text>
<path d="M282 193 L325 193" stroke="#638199" stroke-width="4"/><polygon points="324,184 340,193 324,202" fill="#638199"/>
<rect x="340" y="99" width="256" height="205" fill="#e3f0e8" stroke="#a1c3ac" rx="12"/><text x="360" y="140" class="h">診断計算</text><text x="360" y="178" class="m">合成入力と係数</text><text x="360" y="211" class="m">Decimalで実行</text><text x="360" y="267" class="s success">実際の計算を記録</text>
<path d="M596 193 L640 193" stroke="#638199" stroke-width="4"/><polygon points="640,184 656,193 640,202" fill="#638199"/>
<rect x="655" y="99" width="248" height="205" fill="#e3f0e8" stroke="#a1c3ac" rx="12"/><text x="675" y="140" class="h">独立再読</text><text x="675" y="178" class="m">証拠レシートSHA</text><text x="675" y="211" class="m">結果を再演算</text><text x="675" y="267" class="s success">診断再現PASS</text>
<path d="M903 193 L935 193" stroke="#b98865" stroke-width="4" stroke-dasharray="8 6"/><polygon points="936,184 951,193 936,202" fill="#b98865"/>
<rect x="950" y="99" width="225" height="205" fill="#fff0e3" stroke="#ddb28c" rx="12"/><text x="972" y="140" class="h">正式評価</text><text x="972" y="178" class="m">原本の実数値</text><text x="972" y="211" class="m">式・年次・権限</text><text x="972" y="267" class="s warn">未検証・HOLD</text>
<rect x="38" y="330" width="1124" height="82" rx="10" fill="#eaf0f6"/><text x="60" y="365" class="m">{n}/{n} PASS：実IDブリッジ × 合成係数・入力 × 計算記録 × 再演算</text><text x="60" y="396" class="s">旧A05・Phase3原単位DB・Viewerは変更なし。科学的承認・ROW_VERIFIED昇格は禁止。</text></svg>'''
(P/'FIG01_EXECUTION_BOUNDARY.svg').write_text(svg,encoding='utf-8')
cairosvg.svg2png(bytestring=svg.encode(),write_to=str(P/'FIG01_EXECUTION_BOUNDARY.png'),output_width=1800,output_height=660)
md=f'''# LIT Knowledge Core — Design_12 v0.1
## 実行時系譜のレシート生成・再計算照合（診断専用）
2026-12-26 ｜資産 `LIT-KC-DESIGN-12-001` ｜ **技術検査 {n}/{n} PASS／実原単位と科学的承認HOLD**

### 1. 目的
Design_11では原本IDの実在と証拠ファイルのバイト照合はできたが、証拠JSONの自称ではその係数が計算に実際使用されたことを証明できなかった。Design_12では、限定された計算エンジンが**計算と同時に**係数・規則のID、入力、出力、計算式種別をレシートに記録し、別経路でそのレシートを読み戻して再演算する最小契約を実装した。

### 2. 実証の範囲
- **実体あり**：Design_07検収ZIP内の `identity_bridge.sqlite`（SHA256 `564be27d…224bf3dc`）を読み取り専用で使用。これに入っている実Phase3の `coefficient_values` と `calculation_rules` の既存IDを選択し、該当IDが参照DB内に存在することを検査した。
- **合成のみ**：係数の数値 `2.4 synthetic_unit/m2`、入力面積 `12.5 m2`、乗法式 `synthetic_multiply_v1` は合成fixture。結果 `30.00 synthetic_unit` は実A05評価値ではない。Phase3原本DBから数値・正式計算式を取り出していない。
- **未実施**：Mac原本SQLiteの今回の再取得、実係数の値・式・適用条件・対象年の意味照合、真正な署名・権限認証、A05行再計算、Viewer接続。

### 3. 契約
`execution_receipt.py` は、実IDブリッジSHA、係数・規則の版付きキー、合成計算入力、Decimal演算結果、版付き実行契約、未承認状態をまとめたレシートを新規出力する。`replay_receipt` はSHA、ID存在、式識別子、単位、計算値を再検証。出力は `REPLAY_VERIFIED_DIAGNOSTIC` または `HOLD` のみで、`ROW_VERIFIED`・`APPROVED` に昇格する機能はない。

ハッシュはバイト整合性を示すが、署名や独立した計算エンジン認証を示さない。今回の再演算は**同一演算仕様に基づく再実行**であり、独立した科学モデルの真値検証でもない。

### 4. 検査結果
**{n}/{n} PASS**。実ブリッジSHA、実在ID、計算出力、レシート再演算、上書き拒否、誤ID、誤式、誤単位、非有限数、浮動小数入力、出力改ざん、再ハッシュしても結果・承認が不正ならHOLD、ブリッジ破損時HOLDを確認。処理した入力の全数は**合成1件**であり、12指標・27評価変種を実計算した実績ではない。

### 5. 設計判断と次ゲート
原本ID参照 → **実行と同時に構成したレシート** → 再演算という技術的連結は成立。ただし、`IDENTITY_ONLY` IDに合成値を当てはめても、Phase3登録済み係数を使用したという意味的証拠にはならない。次工程では**Mac原本の係数値・計算規則・適用規則の読取照合、用法・年次・単位の検証、責任のある実行エンジンの登録**を最初の1指標に限って実施すべき。既存A05に推定IDを付与しない。

**研究責任者ゲート：Design_12の診断実行・再演算契約はPASS、実係数適用・A05行・科学的承認・本番接続はHOLD。**

### 再利用・参照
Design_07実IDブリッジ、Design_10診断Runner契約、Design_11証拠照合。原本のPhase2/Phase3 SQLiteとViewerは不変更。図版の日本語は **Noto Sans CJK JP**、PDF本文は **HeiseiKakuGo-W5** を明示。
'''
(P/'TECHNICAL_REPORT.md').write_text(md,encoding='utf-8')
summary={'asset':'LIT-KC-DESIGN-12-001','test_count':n,'all_pass':True,'actual_identity_source':'Design_07 547-ID bridge','real_coefficients_computed':0,'synthetic_evaluations':1,'a05_existing_result_rows_recomputed':0,'approval':'NOT_APPROVED','gate':'HOLD_RESEARCH_DIRECTOR'}
(P/'PUBLIC_AUDIT_SUMMARY.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
fig=base64.b64encode((P/'FIG01_EXECUTION_BOUNDARY.png').read_bytes()).decode()
body=f'''<h1>Knowledge Core · Design_12</h1><p>実行時系譜のレシート生成・再演算照合</p><p><strong>技術検査 {n}/{n} PASS　｜　科学的承認HOLD</strong>　2026-12-26</p><img alt="実ID参照から合成計算の再演算、正式評価HOLDまで" src="data:image/png;base64,{fig}"/><h2>検証範囲</h2><table><tr><th>検査</th><th>状態</th></tr><tr><td>Design_07実ID参照（547件）</td><td>利用・SHA検証</td></tr><tr><td>実在する係数・式のID参照</td><td>PASS（ID存在のみ）</td></tr><tr><td>合成数値1件の計算・再演算</td><td>PASS（合成）</td></tr><tr><td>原本の実係数値・式・適用条件</td><td>未検証</td></tr><tr><td>旧A05評価行・科学的採用</td><td>HOLD</td></tr></table><h2>境界</h2><p>レシートのSHAが合致しても、実行エンジンの外部署名や原単位の科学的適用は自動で証明されない。信頼状態は <strong>REPLAY_VERIFIED_DIAGNOSTIC</strong> まで。</p><p>元A05・Phase3 SQLite・Viewerを変更せず、正式原単位のIDと合成数値の混同を禁止する。</p>'''
css="body{font-family:'Noto Sans CJK JP','Hiragino Kaku Gothic ProN',sans-serif;max-width:930px;margin:30px auto;padding:0 24px;line-height:1.8;color:#243749}h1{color:#1c4766}h2{border-bottom:1px solid #b9cbd9}img{width:100%}table{border-collapse:collapse;width:100%}th,td{border:1px solid #bfd0dc;padding:9px;text-align:left}strong{color:#23634c}"
(P/'TECHNICAL_REPORT.html').write_text(f'<!doctype html><html lang="ja"><head><meta charset="UTF-8"><title>Design_12</title><style>{css}</style></head><body>{body}</body></html>',encoding='utf-8')
pdfmetrics.registerFont(UnicodeCIDFont('HeiseiKakuGo-W5'))
normal=ParagraphStyle('n',fontName='HeiseiKakuGo-W5',fontSize=9.3,leading=15,spaceAfter=7)
h=ParagraphStyle('h',parent=normal,fontSize=14,leading=21,spaceAfter=9)
s=ParagraphStyle('s',parent=normal,fontSize=11,leading=17,spaceBefore=8)
story=[Paragraph('LIT Knowledge Core — Design_12',h),Paragraph('実行系譜レシートと再演算の診断契約',s),Paragraph(f'2026-12-26 ｜ 合成試験 {n}/{n} PASS ｜ 実係数の科学的承認HOLD',normal),Image(str(P/'FIG01_EXECUTION_BOUNDARY.png'),width=519,height=190),Spacer(1,9)]
for title,txt in [('検証対象','Design_07の原本版付きID参照SQLiteをSHA照合し、実在する係数・計算規則のIDを読み取った。ただし、数値と乗法演算は合成fixtureであり、実Phase3登録係数の値・式ではない。'),('計算記録と再演算','合成入力12.5 m2 × 合成係数2.4 synthetic_unit/m2 = 30.00 synthetic_unit。計算時にID・入力・出力・式契約・SHAをレシートに記録し、再読して再演算を実施。'),('検証結果',f'{n}/{n} PASS。ID・式・単位・出力の不一致、再ハッシュされた偽の出力・承認、非有限数や上書き、ブリッジSHA不一致を拒否した。A05既存392,877行の再計算は行っていない。'),('科学的判断ゲート','これは診断用の計算再現契約である。実原単位値、年次・単位・適用条件、証拠の実行権限、行単位の科学的承認、Viewer統合は未検証。原本SQLite・A05・Viewerは変更せず、研究責任者ゲートで停止。')]:story.extend([Paragraph(title,s),Paragraph(txt,normal)])
SimpleDocTemplate(str(P/'TECHNICAL_REPORT.pdf'),pagesize=A4,rightMargin=37,leftMargin=37,topMargin=33,bottomMargin=34).build(story)
manifest={'asset':'LIT-KC-DESIGN-12-001','files':{},'tests':n,'scope':'public report and synthetic code only'}
for x in sorted(P.iterdir()):
 if x.is_file() and x.name not in ('MANIFEST.json','build_report.py'):
  raw=x.read_bytes();manifest['files'][x.name]={'size':len(raw),'sha256':hashlib.sha256(raw).hexdigest()}
(P/'MANIFEST.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('ok',[(k,v['size']) for k,v in manifest['files'].items()])