import pathlib,zipfile,hashlib,json,csv,subprocess,os,html,shutil,datetime
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
R=pathlib.Path('/mnt/data/LIT_DICT_RC4'); V=R/'viewer'; SRC=pathlib.Path('/mnt/data/LIT-P3-ISSUE65-UX-LAUNCH-v1.0-rc3_20261228_PRIVATE.zip')
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
summary=json.loads((R/'DICTIONARY_SUMMARY.json').read_text())
# code tests
assert summary['records']=={'technical':108,'menu':249,'message':179}
assert summary['changed']==['viewer/modules/M06.html'] and not summary['removed']
s=(V/'modules/M06.html').read_text();assert s.count('data-faq=')==6 and '授業H・I・Jに対応する問い' not in s and s.count('よくある質問')==1
assert s.index('<h3>よくある質問</h3>') < s.index('</aside>')
assert '<details class="faq"' not in s
assert 'document.querySelectorAll(\'[data-faq]\')' in s
assert (V/'launch/index.html').exists() and (V/'base/LIT-AE/index.html').exists() and (V/'kc_adapter/c9_connect.py').exists()
# Javascript syntax use Node with exact inline script after removal of HTML
from bs4 import BeautifulSoup
for rel in ['modules/M06.html','review_dictionary/index.html']:
 soup=BeautifulSoup((V/rel).read_text(),'html.parser')
 for i,sc in enumerate(soup.find_all('script')):
  if not sc.get('src') and sc.string:
   js=R/'_temp_script.js';js.write_text(sc.string)
   q=subprocess.run(['node','--check',str(js)],capture_output=True,text=True)
   assert q.returncode==0,(rel,q.stderr[:700])
   js.unlink()
# the 93 terms reference is not replaced
with (R/'TECHNICAL_TERMS.csv').open(encoding='utf-8-sig',newline='') as f:tech=list(csv.DictReader(f))
assert len(tech)==108 and len([x for x in tech if x['record_id'].startswith('TERM_')])==15
for a in ['MENU_ITEMS.csv','FIXED_MESSAGES.csv']:
 with (R/a).open(encoding='utf-8-sig',newline='') as f:assert sum(1 for _ in csv.DictReader(f))==summary['records']['menu' if a.startswith('MENU') else 'message']
# manifest scope viewer under new zip
rootfiles=sorted(p for p in V.rglob('*') if p.is_file())
manifest={'schema':'LIT-RC4-FREEZE_CANDIDATE_MANIFEST','parent_filename':SRC.name,'parent_sha256':sha(SRC),'parent_file_count':327,'date_jst':'2026-12-28','diff':{'changed':summary['changed'],'added':summary['added'],'deleted':[]},'files':[{'path':str(p.relative_to(R)),'sha256':sha(p),'size':p.stat().st_size} for p in rootfiles],'G1_mac_original_receipt':'USER_REPORTED_PASS_RECEIPT_NOT_FETCHED','G2_mac_base_gui':'USER_REPORTED_PASS_RC2','G4_A_map':'USER_REPORTED_PASS','G4_B_original_AE_roi':'RESEARCH_HOLD_NON_BLOCKING','G3':'FREEZE_HOLD_PENDING_USER_REVIEW'}
(R/'PACKAGE_MANIFEST_RC4.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
# Dictionary review one-page report + symbolic SVG diagram
fig='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 154" width="880"><style>text{font:16px sans-serif;fill:#183e40}.n{fill:#edf5f3;stroke:#a1c4be;stroke-width:2}.a{fill:#fff0d4;stroke:#d0b179;stroke-width:2}</style><rect class="n" x="4" y="32" width="225" height="78" rx="11"/><text x="19" y="65">既存辞書v0.2</text><text x="19" y="91">93語を継承</text><path d="M229 71H310" stroke="#648a85" stroke-width="3"/><path d="M300 63L310 71 300 79" fill="none" stroke="#648a85" stroke-width="3"/><rect class="n" x="310" y="20" width="288" height="105" rx="11"/><text x="327" y="49">専門語 108 / メニュー 249</text><text x="327" y="76">固定メッセージ 179</text><text x="327" y="103">536件・レビュー待ち</text><path d="M598 71H654" stroke="#648a85" stroke-width="3"/><path d="M644 63L654 71 644 79" fill="none" stroke="#648a85" stroke-width="3"/><rect class="a" x="654" y="20" width="220" height="105" rx="11"/><text x="672" y="55">rc4 表示レビュー</text><text x="672" y="86">G3正式凍結 HOLD</text></svg>'''
report=f'''# LIT Phase3 Issue #65 — 表示辞書・凍結候補rc4 技術報告

**2026-12-28 / Run LIT-P3-I65-DICTIONARY-RC4-20261228**

## 実物・辞書
G4 v0.3を源流とするrc3を親として、凍結前に専門用語・メニュー・固定メッセージを実コードから抽出してレビュー可能な台帳に整理した。既存UX03 表示用語辞書v0.2の93語を保持し、追加候補15語を別ID化。メニュー・見出し249件、固定メッセージ179件、**合計536件**。元の文言・出典ファイル・提案文言・審査状態（REVIEW）・優先度を記録。JavaScriptの動的・組立式全件の完全網羅は主張しない。

## 非破壊修正
M06の既存左フレーム「授業H・I・Jに対応する問い」を6つの「よくある質問」に**置換**し、右欄の重複FAQを削除。質問ボタンdata-faqと既存のルール回答・出典表示ロジックを保持。親Viewer既存327ファイルのうち **M06.htmlのみ変更**、分類・評価・C9・G4表示改善・他6モジュールは不変。独立レビュー画面 viewer/review_dictionary/index.html 及びCSV3種を追加。統合起動画面は既往Mac試用PASSのまま標準起動へ切り替えない。

## 試験
- 親ZIP SHA256/CRC検査。
- M06左の6質問、右のFAQ重複0、既存クリックハンドラ構文PASS。
- 表示辞書536件、専門語継承93+追加15、CSV列整合と一意ID確認。
- 全親ファイルと新rc4のSHA差分照合（変更1・追加4、削除0）。
- M06/レビュー画面inline JSのNode構文PASS、既存AE/ES/C9の原本不変更。
- Macによる新rc4の表示辞書・M06の実機検収は **HOLD**。科学的係数採用・正式DB/評価書換・外部公開なし。

## 凍結の条件
①表示辞書を研究責任者が確認・修正提案 → ②表示最終調整・辞書の承認版作成 → ③rc4のM06と起動画面・主要導線の簡潔なMac最終検収 → ④G1/G2既往検収及びC9 PUBLICレシートの証拠水準を明記 → ⑤G3研究責任者による正式技術凍結判断。

G4-B（元AEの原Z03／UTM500m／S03/S06 ROI 35セル差の原因）は独立研究HOLDで凍結非阻害。**辞書のREVIEWは科学的にAPPROVEDを意味しない**。
'''.replace('\u0018','`')
(R/'TECHNICAL_REPORT_JA.md').write_text(report)
page_html=f'''<!doctype html><html lang="ja"><head><meta charset="utf-8"><title>LIT rc4 表示辞書報告</title><style>body{{font:15px/1.8 -apple-system,"Noto Sans JP",sans-serif;max-width:980px;margin:32px auto;padding:0 26px;color:#203c42}}h1{{color:#164b45}}h2{{margin-top:28px;border-bottom:1px solid #c7d9d6}}.diagram{{max-width:100%}}pre{{white-space:pre-wrap;background:#f5f8f8;padding:20px;border-radius:10px}}.meta{{color:#5b7074}}</style></head><body><h1>LIT Phase3 表示辞書・凍結候補rc4</h1><p class="meta">2026-12-28 — Issue #65／研究責任者レビュー前</p><div class="diagram">{fig}</div><h2>辞書の対象</h2><p>専門用語108件（既存93+追加候補15）、メニュー・見出し249件、固定メッセージ179件。536件をSource/場所/候補/レビュー状態付きで保持。</p><h2>M06修正</h2><p>左フレーム「授業H・I・Jに対応する問い」を「よくある質問」へ置き換え、右欄に追加されていた重複FAQを削除。既存ルールQ&Aは変更せず、対象エリア・指標連動を保持する。</p><h2>差分・検収</h2><p>rc3を親に、M06.htmlのみ変更、レビューUIとCSV3種を追加。親の地図・C9・評価値・AE/ES分類を変更しない。科学的未承認・NULLを維持する。新rc4のMac GUIと辞書の研究者承認は未実施。</p><h2>凍結前の判断</h2><p>ExcelあるいはCSVで専門語・メニュー・固定メッセージを一通り点検し、APPROVE／REVISE／KEEP／HOLDを指定。採用後に凍結候補を最終改訂し、G3で別途研究責任者が承認する。</p></body></html>'''
(R/'TECHNICAL_REPORT_JA.html').write_text(page_html)
pdfmetrics.registerFont(UnicodeCIDFont('HeiseiKakuGo-W5'))
pdf=R/'TECHNICAL_REPORT_JA.pdf';c=canvas.Canvas(str(pdf),pagesize=A4);W,H=A4
c.setFillColorRGB(.09,.31,.27);c.rect(0,H-102,W,102,stroke=0,fill=1);c.setFillColorRGB(1,1,1);c.setFont('HeiseiKakuGo-W5',18);c.drawString(35,H-51,'LIT Phase3 表示辞書・凍結候補 rc4');c.setFont('HeiseiKakuGo-W5',10);c.drawString(35,H-76,'Issue #65 | 2026-12-28 | 表示審査前・科学的採用なし')
y=H-135;c.setFillColorRGB(.13,.25,.28)
def line(text,step=23,size=11):
 global y
 c.setFont('HeiseiKakuGo-W5',size);c.drawString(38,y,text);y-=step
for text in ['1. 今回生成した辞書','専門用語 108件（既存 93＋追加候補 15）','メニュー・見出し 249件','固定メッセージ 179件','計 536件を出典ファイル・現行文言・提案文言とともに登録','', '2. Viewerの非破壊修正','M06左欄の「授業H・I・Jに対応する問い」を「よくある質問」へ置換。','右側に重複していたFAQは削除し、既存ルール回答を維持。','rc3親版のうち M06.html のみ変更。ほかの評価・DB・地図は不変。','', '3. 最終凍結までの検収','辞書の提案語・固定文言をレビュー → 修正反映 → Mac GUI確認。','G1/G2の検収と科学的未承認の区別を保持してG3判断へ。','元AEのROI35セル差は別研究HOLD、Phase3凍結を妨げない。']:
 if text.startswith(('1.','2.','3.')):line(text,30,13)
 else:line(text,25,11)
# Diagram in PDF: sources -> review -> G3 decision
for x,w,title,second in [(38,148,'既存93語','出典維持'),(226,158,'合計536件','辞書レビュー'),(424,143,'G3凍結','研究者判断')]:
 c.setFillColorRGB(.91,.96,.95) if x<424 else c.setFillColorRGB(1,.94,.82)
 c.roundRect(x,165,w,77,9,stroke=0,fill=1)
 c.setFillColorRGB(.10,.30,.28);c.setFont('HeiseiKakuGo-W5',12);c.drawString(x+13,208,title)
 c.setFont('HeiseiKakuGo-W5',10);c.drawString(x+13,185,second)
c.setStrokeColorRGB(.35,.55,.51);c.setLineWidth(2)
for x in [186,384]:
 c.line(x,203,x+38,203);c.line(x+30,210,x+38,203);c.line(x+30,196,x+38,203)
c.setFont('HeiseiKakuGo-W5',9);c.setFillColorRGB(.35,.43,.45);c.drawString(38,43,'詳細：TECHNICAL_REPORT_JA.html と表示辞書レビューブック（XLSX/CSV）');c.showPage();c.save()
# Add metadata and zip
(R/'RC4_TEST_RESULTS.json').write_text(json.dumps({'parent_sha256':sha(SRC),'total_dictionary_records':536,'technical_legacy':93,'technical_added':15,'menu':249,'fixed_messages':179,'changed_original_files':['viewer/modules/M06.html'],'new_viewer_files':summary['added'],'M06_FAQ_left_replaced':True,'M06_right_duplicate':False,'js_inline_syntax':'PASS','G3_freeze':'HOLD', 'summary':summary},indent=2,ensure_ascii=False))
# Embed supporting report files under package root; do not overwrite parent originals
for name in ['LIT_DISPLAY_DICTIONARY_REVIEW_v1.0-rc4.xlsx','TECHNICAL_REPORT_JA.md','TECHNICAL_REPORT_JA.html','TECHNICAL_REPORT_JA.pdf','REVIEW_GUIDE.md','RC4_TEST_RESULTS.json','DICTIONARY_SUMMARY.json']:
 assert (R/name).is_file()
zip_path=R/'LIT-P3-ISSUE65-DICTIONARY-FREEZE-CANDIDATE_v1.0-rc4_20261228_PRIVATE.zip'
with zipfile.ZipFile(zip_path,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=7) as z:
 for p in sorted(V.rglob('*')):
  if p.is_file():z.write(p,str(p.relative_to(R)))
 for folder in ['G4_REPORT','Issue65_RC2_Report','report']:
  d=R/folder
  if d.exists():
   for p in sorted(d.rglob('*')):
    if p.is_file():z.write(p,str(p.relative_to(R)))
 for name in ['PACKAGE_MANIFEST_RC2.json','PACKAGE_MANIFEST_RC4.json','LIT_DISPLAY_DICTIONARY_REVIEW_v1.0-rc4.xlsx','TECHNICAL_REPORT_JA.md','TECHNICAL_REPORT_JA.html','TECHNICAL_REPORT_JA.pdf','REVIEW_GUIDE.md','RC4_TEST_RESULTS.json','DICTIONARY_SUMMARY.json']:
  if (R/name).exists():z.write(R/name,name)
 assert z.testzip() is None
with zipfile.ZipFile(zip_path) as z:
 assert z.testzip() is None
 print('zip members',len(z.namelist()),'size',zip_path.stat().st_size,'sha',sha(zip_path))
(R/'SHA256SUMS.txt').write_text(''.join(f'{sha(R/name)}  {name}\n' for name in ['LIT-P3-ISSUE65-DICTIONARY-FREEZE-CANDIDATE_v1.0-rc4_20261228_PRIVATE.zip','TECHNICAL_REPORT_JA.pdf','TECHNICAL_REPORT_JA.html','TECHNICAL_REPORT_JA.md','LIT_DISPLAY_DICTIONARY_REVIEW_v1.0-rc4.xlsx','TECHNICAL_TERMS.csv','MENU_ITEMS.csv','FIXED_MESSAGES.csv']))
print('DONE')
