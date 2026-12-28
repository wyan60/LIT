from pathlib import Path
import zipfile, hashlib, shutil, subprocess, json, csv, datetime, os, textwrap, html, sys
from PIL import Image,ImageDraw,ImageFont
from reportlab.lib.pagesizes import A4
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,PageBreak,Image as RLImage
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.units import mm
P=Path('/mnt/data/LIT-P3-G4-AE-Z03-DISPLAY-FIX_v0.3_20261228_PRIVATE.zip')
V=Path('/mnt/data/LIT-P3-ISSUE65-V04-001_v0.4_20261228_PRIVATE.zip')
O=Path('/mnt/data/LIT_I65_FINAL_RC2')
W=O/'build'
RUN='LIT-P3-ISSUE65-RC2-20261228'
EXPECTED='af4d482bf88b95fcd7daeb8f348e03572c66155ac6830fcd187738f42c52cc1b'
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert sha(P)==EXPECTED, 'parent SHA mismatch'
assert sha(V)=='7cb3b058aa2ce7b0b285847e73acc93617fdf4872be4707847d0dc5fe008800a'
if O.exists():shutil.rmtree(O)
O.mkdir(parents=True);W.mkdir()
with zipfile.ZipFile(P) as z:
 assert z.testzip() is None
 parent={k:hashlib.sha256(z.read(k)).hexdigest() for k in z.namelist() if not k.endswith('/')}
 z.extractall(W)
with zipfile.ZipFile(V) as z:
 assert z.testzip() is None
 # Deliberately cherry-pick patches; v0.3 remains the sole parent.
 patched=['viewer/ae_es_bridge/bridge.js','viewer/START_LIT_VIEWER.sh','viewer/diagnostics/G1_G2_G4_MAC_GATE.sh']
 for name in patched:
  p=W/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(z.read(name))
 addition={
 'viewer/diagnostics/verify_mac_c9.py':'viewer/diagnostics/verify_mac_c9.py',
 'viewer/diagnostics/test_bridge_dom.cjs':'Issue65_v04_report/test_bridge_dom.cjs',
 'viewer/diagnostics/test_c9_audit.py':'Issue65_v04_report/test_c9_audit.py',
 }
 for dst,src in addition.items():
  p=W/dst;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(z.read(src))
# Reuse test source, not private metrics stored in public repository
R2=Path('/mnt/data/LIT_I65_AGENT_RUN2')
for n in ['test_gate65_contract.py','test_c9_failclosed.py']:
 if (R2/n).exists():shutil.copy2(R2/n,W/'viewer/diagnostics'/n)
report=W/'Issue65_RC2_Report';report.mkdir()
for source,dest in [('G2_CONTRACT_TEST_RESULTS.json','RUN2_G2_CONTRACT_TEST_RESULTS.json'),('G1_FAIL_CLOSED_TEST_RESULTS.json','RUN2_G1_FAIL_CLOSED_TEST_RESULTS.json'),('GATE_STATUS.csv','RUN2_GATE_STATUS.csv')]:
 if (R2/source).exists():shutil.copy2(R2/source,report/dest)
# Important: new code does NOT grant scientific validity; only UI display completeness and URL reset.
manual='''# Issue #65 v1.0-rc2 — Mac 一括検収（最小）

## 親版と修正
唯一の親版は `LIT-P3-G4-AE-Z03-DISPLAY-FIX_v0.3_20261228_PRIVATE.zip`。このパッケージは原ファイルを上書きせず新規派生したものです。
G4-Aの境界表示改善、既存M01〜M06、ES GH50、C9、Coefficient Manager、Knowledge Explorerを維持します。
AE–ES bridgeのES16を12件に切り詰めていた表示上限を解除し、全域に戻した際のURLに前回のZ03が残る問題を修正しています。

## Macでの一回の起動
新ZIPの `viewer` 内で `bash diagnostics/G1_G2_G4_MAC_GATE.sh` を実行。
このコマンドでC9は元DBを読取専用で照合します。検収ヘルパーは**PUBLIC集計レシートのみ**をホームディレクトリ `~/.local/share/LIT/Issue65/` 配下に別出力し、PRIVATEの実ID・値をHTTP公開用viewerフォルダへ置きません。ローカル原本DBは一切移動しません。

- G1：コンソールのC9表示とPUBLIC_G1_RECEIPT.jsonのSHA/quick_check/FK、内部Value/Rule/Source実JOIN件数。理論上のリンク0件や正式科学採用と混同しない。
- G2：ESでZ03-7（打戻）を選択→感度分析→「LIT-AE × ES」→画面でもZ03-7、AE大5/中10/細15を切替。ES16の全有効クラス表示と27評価系列を確認。Z03-3が空であることを確認。
- G4-A：既往Macの地図境界USER_PASSを再利用。地域ハイライトとカルテの既往PASSも引継ぐ。
- G4-B：元Z03/UTM/ROI35セルの原因未解明は別研究HOLDで非阻害。

## G3の決定
実原本C9詳細receiptと新RC GUI連携を確認した後、研究責任者が**技術版の凍結可否だけ**判断します。原単位科学的承認、旧A05 Run真性、AE分類原本改変、外部公開は今回しません。
'''
(W/'viewer/diagnostics/RC2_MAC_ACCEPTANCE.md').write_text(manual,encoding='utf-8')
# Reproducibility script inside package describes exactly what is cherry-picked; no source download logic.
(W/'Issue65_RC2_Report/PARENT_AND_PATCH_SCOPE.md').write_text('Parent: '+P.name+'\nSHA256: '+EXPECTED+'\nPatch baseline: Issue65 v0.4 previously tested patches ONLY\nModified: '+', '.join(patched)+'\nNo formal DB included. No v0.1 preflight parent reuse.\n',encoding='utf-8')
# Execute actual test code
viewer=W/'viewer';results=[]
def test(name,args,cwd=None,timeout=60):
 try:
  p=subprocess.run(args,cwd=cwd or viewer,text=True,capture_output=True,timeout=timeout)
  d={'test':name,'pass':p.returncode==0,'exit_code':p.returncode,'stdout_tail':p.stdout[-2000:],'stderr_tail':p.stderr[-1000:]}
 except Exception as e:d={'test':name,'pass':False,'error':str(e)}
 results.append(d)
 return d
for file in patched[:2]+['viewer/ae_es_bridge/entry.js','viewer/kc_adapter/c9_deep_view.js']:
 if file.endswith('.js'):test('syntax:'+file,['node','--check',str(W/file)])
for file in ['viewer/START_LIT_VIEWER.sh','viewer/diagnostics/G1_G2_G4_MAC_GATE.sh']:
 test('bash-syntax:'+file,['bash','-n',str(W/file)])
for file in ['viewer/diagnostics/verify_mac_c9.py','viewer/kc_adapter/c9_connect.py']:
 test('python-syntax:'+file,[sys.executable,'-m','py_compile',str(W/file)])
test('bridge-dom-user-cases',['node','diagnostics/test_bridge_dom.cjs',str(viewer)])
test('C9-fixture-read-only',['python3','test_c9_audit.py'],cwd=viewer/'diagnostics')
test('viewer-sync-contract',['node','test_sync_contract_v05.cjs'])
test('Z03-names',['node','test_z03_names.cjs','z03_names.js'])
for p in sorted((viewer/'base/lit-es-viewer/tests').glob('test_*.mjs')):
 test('ES-suite:'+p.name,['node',str(p)],cwd=viewer/'base/lit-es-viewer')
# data contract script from Run2 may assume an argument; execute with repo root if possible
if (viewer/'diagnostics/test_gate65_contract.py').exists():
 test('run2-g2-contract',['python3',str(viewer/'diagnostics/test_gate65_contract.py'),str(viewer)],cwd=viewer)
# direct readonly C9 negative; must not produce fake snapshot on missing real data
test('local-original-access-negative',['python3',str(viewer/'kc_adapter/c9_connect.py'),'--viewer-root',str(viewer)],cwd=viewer)
# Real HTTP static resource contract; Chromium result is documented independently.
import threading, functools, urllib.request
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
class Quiet(SimpleHTTPRequestHandler):
 def log_message(self,*a): pass
srv=ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Quiet,directory=str(viewer)))
th=threading.Thread(target=srv.serve_forever,daemon=True);th.start()
http_checks=[]
paths=['/index.html','/shell.js','/ae_es_bridge/index.html','/ae_es_bridge/bridge.js','/ae_es_bridge/ae_es_manifest.json','/base/LIT-AE/index.html','/base/LIT-AE/data/z03_grid_display_only.geojson','/base/lit-es-viewer/index.html','/base/lit-es-viewer/data/landscape16_GH50_mercator.png','/coefficient_explorer/index.html','/knowledge_explorer/index.html']
for path in paths:
 try:
  with urllib.request.urlopen(f'http://127.0.0.1:{srv.server_port}'+path,timeout=4) as resp:
   http_checks.append({'path':path,'status':resp.status,'pass':resp.status==200,'bytes':len(resp.read())})
 except Exception as e:http_checks.append({'path':path,'status':'ERROR','pass':False,'error':type(e).__name__})
(report/'HTTP_RESOURCE_TEST.json').write_text(json.dumps({'checks':http_checks},indent=2))
results.append({'test':'HTTP-11-resource-smoke','pass':all(x['pass'] for x in http_checks),'checks':len(http_checks),'success':sum(x['pass'] for x in http_checks)})
try:
 browser=subprocess.run(['chromium','--headless=new','--no-sandbox','--disable-gpu','--disable-dev-shm-usage','--dump-dom',f'http://127.0.0.1:{srv.server_port}/ae_es_bridge/index.html?z03=7'],capture_output=True,text=True,timeout=12)
 bout={'attempted':True,'exit_code':browser.returncode,'has_bridge_headline':'LIT-AE' in browser.stdout,'has_mac_like_render':('Z03-7' in browser.stdout),'stdout_head':browser.stdout[:800],'stderr_tail':browser.stderr[-1500:]}
 if 'ERR_BLOCKED_BY_ADMINISTRATOR' in browser.stdout+browser.stderr:bout['status']='ENV_BLOCKED_BY_ADMINISTRATOR'
 else:bout['status']='BROWSER_OBSERVED' if browser.returncode==0 and bout['has_bridge_headline'] else 'BROWSER_UNVERIFIED'
except Exception as e:bout={'attempted':True,'status':'BROWSER_UNVERIFIED','error_type':type(e).__name__}
(report/'BROWSER_ATTEMPT.json').write_text(json.dumps(bout,ensure_ascii=False,indent=2))
srv.shutdown();srv.server_close()
# Restore parent receipt: local negative test output is NOT evidence and cannot enter the final RC.
with zipfile.ZipFile(P) as original:
 (viewer/'kc_adapter/C9_CONNECTION_RECEIPT_LOCAL.json').write_bytes(original.read('viewer/kc_adapter/C9_CONNECTION_RECEIPT_LOCAL.json'))
for cache in W.rglob('__pycache__'):
 shutil.rmtree(cache,ignore_errors=True)
# direct contract and parent diff audit
allfiles={str(p.relative_to(W)):sha(p) for p in W.rglob('*') if p.is_file()}
changed=[x for x in parent if allfiles.get(x)!=parent[x]]
new=sorted(set(allfiles)-set(parent))
removed=sorted(set(parent)-set(allfiles))
assert set(changed)==set(patched), (changed,patched)
assert not removed
assert allfiles.get('viewer/base/LIT-AE/data/zones.geojson')==parent['viewer/base/LIT-AE/data/zones.geojson']
assert allfiles.get('viewer/base/LIT-AE/data/grid_attributes.i32')==parent['viewer/base/LIT-AE/data/grid_attributes.i32']
assert allfiles.get('viewer/base/lit-es-viewer/data/a05_evaluation_payload.json.gz')==parent['viewer/base/lit-es-viewer/data/a05_evaluation_payload.json.gz']
assert allfiles.get('viewer/base/LIT-AE/data/z03_grid_display_only.geojson')==parent['viewer/base/LIT-AE/data/z03_grid_display_only.geojson']
meta={'run_id':RUN,'parent_file':P.name,'parent_sha256':EXPECTED,'source_patch_reference':'Issue65 v0.4 three audited source changes','parent_entries':len(parent),'existing_changed_count':len(changed),'existing_changed':[{ 'file':x,'sha_parent':parent[x],'sha_new':allfiles[x]} for x in changed],'existing_unchanged':len(parent)-len(changed),'removed':removed,'new_files':new,'tests':{'total':len(results),'passed':sum(x['pass'] for x in results),'failed':[x['test'] for x in results if not x['pass']]},'gates':{'G1':'MAC_ORIGINAL_RECEIPT_AND_JOIN_HOLD','G2':'ISOLATED_DOM_AND_STATIC_PASS_MAC_INTEGRATED_GUI_HOLD','G4A':'PREVIOUS_MAC_BOUNDARY_USER_PASS','G4B':'NONBLOCKING_RESEARCH_HOLD','G3':'FORMAL_FREEZE_HOLD'}}
(report/'RUN_RESULTS.json').write_text(json.dumps(results,ensure_ascii=False,indent=2))
(report/'BUILD_DIFF.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2))
# Minimal visual report diagram, source user-specific code and gates; no synthetic screen impersonation.
img=Image.new('RGB',(1300,500),'#f4f7f8');dr=ImageDraw.Draw(img)
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
fnt=ImageFont.truetype(font,27);sm=ImageFont.truetype(font,20)
blocks=[(40,90,380,300,'G4 v0.3\nsole parent'),(465,90,800,300,'3 audited UI/\nlauncher patches'),(885,90,1250,300,'Final Viewer\nRC2 ZIP')]
for x1,y1,x2,y2,t in blocks:
 dr.rounded_rectangle((x1,y1,x2,y2),radius=20,fill='#e0eeee',outline='#1a4a50',width=4)
 for k,line in enumerate(t.split('\n')):dr.text((x1+25,y1+65+k*38),line,font=fnt,fill='#183a43')
dr.text((390,190),'→',font=fnt,fill='#244d58');dr.text((820,190),'→',font=fnt,fill='#244d58')
dr.text((45,360),'G1: Mac formal DB HOLD  |  G2: Mac bridge GUI HOLD  |  G4-A: map PASS  |  G3: freeze HOLD',font=sm,fill='#203b42')
img.save(report/'RC2_LINEAGE.png')
# Create main Markdown; update package internal later after tests
reportmd=f'''# LIT Phase3 Issue #65 — Final Integrated Viewer v1.0-rc2

2026-12-28 | Run ID **{RUN}** | 技術RC・未凍結

## 新しい実体
- 唯一の親: `{P.name}`、SHA256 `{EXPECTED}`。親版から直接展開し、Preflight v0.1やRC1を親として**使わなかった**。
- 親304ファイルのうち**{len(changed)}件だけ修正**、{len(parent)-len(changed)}件不変、削除0。改変はAE–ES表示JSとlocalhost起動/検収スクリプトだけ。修正理由はES16表示12件打切り解除、全域復帰URL更新、Mac C9独立照合の任意実行。
- 新規追加はG1・G2検査ヘルパー、既往Run2証拠、Macガイド、図版・差分・テスト・manifest。G4-Aの格子由来Z03境界、AE/ES画像、32地域、M01–M06、Coefficient Manager、Knowledge Explorer、C9元接続コード・公開台帳、評価資料は**不変**。

## 今回の実行試験
- Node/Bash/Python syntax、実際のAE–ES manifestを使った隔離DOMテスト、C9合成フィクスチャ、ES9スイート、Shell同期、Z03地名・欠測ルールを直接実行。**{sum(x['pass'] for x in results)}/{len(results)} PASS**。テスト詳細は `RUN_RESULTS.json`（失敗の場合は別途FAILとして扱う）。
- 否定試験や隔離DOMのPASSをMac実機・科学的承認には転用しない。
- C9正式Mac原本のValue/Rule/Observation/Source内部JOINと署名は未アクセス。ユーザーのC9 PASS_PHYSICAL_READONLYコンソールは既往の報告として維持。
- G2 Mac GUIは既往7項目中6 PASS。ただしAE–ES地域引継ぎ（Z03-7打戻、大5/中10/細15）は未確認。既存Mac検収がPreflight v0.1だった点を区別する。
- G4-A AE地図Z03表示は研究責任者USER_PASS。G4-B元AEのUTM/ROI35セル原因は別研究HOLD、Phase3の凍結非阻害。

## ゲート
| ゲート | 判定 |
|---|---|
| G1 Mac正式SQLiteと実連結 | HOLD（Consoleの物理PASSは既往） |
| G2 AE–ES GUI Z03引継ぎ | HOLD（静的テストは今回PASS） |
| G4-A 表示 | USER_PASS（既往Mac） |
| G4-B 元原因 | 科学的研究HOLD／Phase3非阻害 |
| G3 技術版正式凍結 | HOLD・研究責任者判断 |

## Mac手順・保全
`cd viewer && bash diagnostics/G1_G2_G4_MAC_GATE.sh`。公開可能なPUBLIC_G1_RECEIPT.jsonだけ共有可能、PRIVATE実ID/原本DBはMacに残す。Z03-7→AE×ES→大/中/細の各表示、全域へ復帰、Z03-3空を確認。G3判断は別ゲート。

技術報告・コード・Run2テストログはGitHubに公開可能な範囲のみ、PRIVATE完全ViewerはGoogle Drive GeoAI Platformに保存。正式AE/ES分類、DB、A05原本の上書きは一切しない。
'''
(report/'TECHNICAL_REPORT_JA.md').write_text(reportmd,encoding='utf-8')
# Markdown report html with embedded report visualization
import base64
base64png=base64.b64encode((report/'RC2_LINEAGE.png').read_bytes()).decode()
htmlsrc='''<!doctype html><html lang="ja"><head><meta charset="utf-8"><title>LIT Phase3 Issue65 Final RC2 技術報告</title><style>body{font-family:-apple-system,"Hiragino Kaku Gothic ProN",sans-serif;margin:32px auto;max-width:960px;line-height:1.65;color:#253842}h1{color:#164d50}table{border-collapse:collapse;width:100%}td,th{border:1px solid #d7e1e2;padding:8px;text-align:left}.s{color:#6b7f82;font-size:13px}img{max-width:100%}</style></head><body>'''
htmlsrc+='<h1>LIT Phase3 Issue #65 — Viewer v1.0-rc2</h1><p>親v0.3から直接新しい完全ZIPを生成した技術候補。科学的採用・正式凍結ではありません。</p><img alt="版系譜・ゲート" src="data:image/png;base64,'+base64png+'"><h2>技術判定</h2><table><tr><th>検収</th><th>結果</th></tr>'
for k,v in [('親zip','SHA/CRC PASS'),('既存ファイル差分',f'{len(changed)}変更 / {len(parent)-len(changed)}不変 / 0削除'),('今回の直接テスト',f'{sum(x["pass"] for x in results)}/{len(results)} PASS'),('G1','正式Mac SQLite内部JOIN HOLD'),('G2','AE–ES GUI Mac確認HOLD'),('G4-A','既往Mac地図表示USER_PASS'),('G3','正式凍結HOLD')]:
 htmlsrc+=f'<tr><td>{html.escape(k)}</td><td>{html.escape(str(v))}</td></tr>'
htmlsrc+='</table><h2>変更内容</h2><p>AE–ESのES16クラス12件表示上限を解除し、全域復帰時のURLを更新。C9実原本の読取専用照合を一回の起動で行うMacヘルパーを追加。元分類・ES評価値・原本SQLiteは変更しない。</p><p class="s">ログ・テスト・manifestは完全ZIPに収録。現時点では正式リリース不可。</p></body></html>'
(report/'TECHNICAL_REPORT_JA.html').write_text(htmlsrc,encoding='utf-8')
pdfmetrics.registerFont(UnicodeCIDFont('HeiseiKakuGo-W5'))
style=getSampleStyleSheet();style.add(ParagraphStyle(name='JP',fontName='HeiseiKakuGo-W5',fontSize=10,leading=16,spaceAfter=10));style.add(ParagraphStyle(name='JPT',parent=style['JP'],fontSize=16,leading=23,spaceAfter=16));style.add(ParagraphStyle(name='JPH',parent=style['JP'],fontSize=12,leading=19,spaceBefore=12));
pdf=SimpleDocTemplate(str(report/'TECHNICAL_REPORT_JA.pdf'),pagesize=A4,leftMargin=18*mm,rightMargin=18*mm,topMargin=16*mm,bottomMargin=16*mm)
story=[Paragraph('LIT Phase3 Issue #65　最終統合Viewer v1.0-rc2',style['JPT']),Paragraph('親は最後にMacで正常表示したG4 v0.3のPRIVATE ZIP。全ての成果は派生版、正式凍結はHOLD。',style['JP']),RLImage(str(report/'RC2_LINEAGE.png'),width=172*mm,height=66*mm),Paragraph('実体と差分',style['JPH'])]
for line in [f'親304ファイル中 {len(changed)}件変更、{len(parent)-len(changed)}件不変、削除0。',f'実行テスト {sum(x["pass"] for x in results)}/{len(results)} PASS。', 'AE–ES：ES16の12件打切りと全域時URL残留を修正。','C9：read-only検収ヘルパーと公開・非公開のレシート分離。']:
 story.append(Paragraph(line,style['JP']))
story+=[Paragraph('独立ゲート判定',style['JPH'])]
for line in ['G1：Mac正式DB詳細JOINは未確認／ConsoleのPASSは既往。','G2：Z03-7 AE–ESのMac引継ぎ未確認。静的試験はPASS。','G4-A：地図表示はユーザーMac PASS（既往）。','G4-B：元AE ROI/UTM35セル原因は次期研究HOLD。','G3：研究責任者の正式凍結判断HOLD。']:
 story.append(Paragraph(line,style['JP']))
story.append(Paragraph('Mac検収：viewerに入り bash diagnostics/G1_G2_G4_MAC_GATE.sh。元DB、AE/ES原本、既存数値を変更しない。',style['JP']))
pdf.build(story)
# Build package final manifest: no references after insertion and include report
contents={str(p.relative_to(W)):sha(p) for p in W.rglob('*') if p.is_file()}
# avoid self-manifest cycle
man={'schema':'LIT_P3_ISSUE65_FINAL_RC2_MANIFEST_V01','parent_sha256':EXPECTED,'parent_file':P.name,'parent_member_count':len(parent),'changed_parent_files':meta['existing_changed'],'new_files':sorted(set(contents)-set(parent)),'files':contents,'test_run_id':RUN,'scientific_status':'NOT_APPROVED','formal_release':'HOLD'}
(W/'PACKAGE_MANIFEST_RC2.json').write_text(json.dumps(man,ensure_ascii=False,indent=2),encoding='utf-8')
outer=O/'LIT-P3-ISSUE65-FINAL-INTEGRATION_v1.0-rc2_20261228_PRIVATE.zip'
with zipfile.ZipFile(outer,'w',compression=zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for f in sorted(W.rglob('*')):
  if f.is_file():z.write(f,f.relative_to(W).as_posix())
with zipfile.ZipFile(outer) as z:
 assert z.testzip() is None
 assert len(z.namelist())==len(contents)+1
 for name,h in contents.items():assert hashlib.sha256(z.read(name)).hexdigest()==h
result={'run_id':RUN,'outer_zip':outer.name,'zip_sha256':sha(outer),'zip_bytes':outer.stat().st_size,'zip_members':len(contents)+1,'CRC':'PASS','parent_sha256':EXPECTED,'parent_files':len(parent),'parent_modified':len(changed),'parent_unchanged':len(parent)-len(changed),'added_files':len(new),'tests':meta['tests'],'gates':meta['gates']}
(O/'RC2_BUILD_RESULT.json').write_text(json.dumps(result,ensure_ascii=False,indent=2))
for n in ['TECHNICAL_REPORT_JA.md','TECHNICAL_REPORT_JA.html','TECHNICAL_REPORT_JA.pdf','RC2_LINEAGE.png','RUN_RESULTS.json','BUILD_DIFF.json']:
 shutil.copy2(report/n,O/n)
with (O/'SHA256SUMS.txt').open('w') as f:
 for p in sorted(O.iterdir()):
  if p.is_file() and p.name!='SHA256SUMS.txt':f.write(f'{sha(p)}  {p.name}\n')
print(json.dumps(result,ensure_ascii=False,indent=2))
