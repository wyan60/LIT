import csv, zipfile, hashlib, json, re, os, shutil, pathlib, html, datetime, subprocess
from bs4 import BeautifulSoup
ROOT=pathlib.Path('/mnt/data/LIT_DICT_RC4'); SRC=pathlib.Path('/mnt/data/LIT-P3-ISSUE65-UX-LAUNCH-v1.0-rc3_20261228_PRIVATE.zip'); EXPECT=None
VIEW=ROOT/'viewer'; VIEW.mkdir(exist_ok=True)
def sha(b):return hashlib.sha256(b).hexdigest()
with zipfile.ZipFile(SRC) as z:
 assert z.testzip() is None
 original={i.filename:sha(z.read(i.filename)) for i in z.infolist() if not i.is_dir()}
 z.extractall(ROOT)
print('parent',len(original),sha(SRC.read_bytes()))
# Correct M06 sidebar placement only, retaining existing handler and data.
p=VIEW/'modules/M06.html';m=p.read_text(encoding='utf-8');
old=re.search(r'<h3>授業H・I・Jに対応する問い</h3><div class="buttonGrid">.*?</div><p class="muted">地域や指標を切り替えてから、同じ問いを押すと対象が更新されます。</p>',m,re.S)
assert old and len(re.findall('data-q=',old.group()))==6
faq=re.search(r'<details class="faq" id="faq-examples">(.*?)</details>',m,re.S);assert faq and len(re.findall('data-faq=',faq.group()))==6
items=re.findall(r'<div class="faq-item">.*?</div>',faq.group(1),re.S);assert len(items)==6
new='<h3>よくある質問</h3><p class="muted">質問を選ぶと、現在の地域・指標に対応した既存の根拠付き回答を表示します。回答例は研究用であり、科学的な採用を意味しません。</p><div class="faq-side">'+''.join(items)+'</div>'
m=m.replace(old.group(),new,1).replace(faq.group(),'',1).replace('</style>', '.faq-side{display:grid;gap:8px}.faq-side .faq-item{border:1px solid #d7e6e9;background:#f8fbfc;border-radius:8px;padding:8px}.faq-side .faq-item button{width:100%;font-size:13px}.faq-side .faq-item p{font-size:12px;color:#607780;margin:5px 2px 2px}</style>',1)
assert m.count('よくある質問')==1 and '授業H・I・Jに対応する問い' not in m and m.count('data-faq=')==6
p.write_text(m,encoding='utf-8')
# Existing 93-row controlled terminology source
with (ROOT/'DISPLAY_TERMS_v0.2.csv').open(encoding='utf-8-sig',newline='') as f: rows=list(csv.DictReader(f))
header=['record_id','domain','source_path','source_location','current_text','proposed_text','definition_or_context','source','review_status','priority','note']
terms=[]
for i,r in enumerate(rows,1):
 terms.append([r['term_id'],r['domain'],r['source_ref'],r['source_key'],r['display_ja'],r['display_ja'],r['definition_ja'], 'UX03 DISPLAY_TERMS v0.2 / '+r['status'],'REVIEW', 'NORMAL',r.get('notes','')])
# Additional explicit scientific vocabulary from actual live code; avoid pretending definitions are adopted
extra=[('TERM_GH50','GH50','ES 景観評価の基本格子表示','HIGH'),('TERM_GH75','GH75','参考の同質景観ポリゴン','NORMAL'),('TERM_ES16','ES16','ESにおける16の景観評価区分。AE15とは異なる','HIGH'),('TERM_AE15','AE15','AEの細分類15区分。ES16とは異なる','HIGH'),('TERM_Z03','Z03','地区・地域選択ID。計算用10mセルとは空間単位が異なる','HIGH'),('TERM_VALUE','Value','原単位登録値（旧A05の実採用値認定とは別）','HIGH'),('TERM_RULE','Rule','計算規則・適用条件の登録情報','HIGH'),('TERM_RUN','Run','計算実行履歴。旧A05個別行との正式連結は未認定','HIGH'),('TERM_LINEAGE','Data Lineage','計算・値・規則・入力・根拠の系譜','HIGH'),('TERM_SCIENCE','NOT_APPROVED','科学的未承認。数値が存在することとは別','HIGH'),('TERM_NULL','NULL','欠測・未計算。ゼロと区別する','HIGH'),('TERM_HOLD','HOLD','未検証・保留状態。失敗や不存在と区別する','HIGH'),('TERM_GEOFM','GeoFM','地理基盤モデル、AEの景観認識研究の背景','NORMAL'),('TERM_PCA','AE-PCA','AE表現の主成分。最終評価原単位と混同しない','NORMAL'),('TERM_NDVI','NDVI','正規化植生指数。炭素密度そのものではない','NORMAL')]
known={r[0] for r in terms}
for x,lab,definition,priority in extra:
 if x not in known: terms.append([x,'technical_extra','viewer/modules + kc_adapter','source-code term',lab,lab,definition,'Existing project scientific decisions','REVIEW',priority,'not a new scientific adoption'])
# HTML extraction: visible menu elements and fixed prose. Preserve exact source and tag path.
menus=[];messages=[]; seenmenu=set();seenmsg=set()
paths=[x for x in original if x.endswith('.html') and (x.startswith(('viewer/modules/','viewer/','viewer/launch/','viewer/base/LIT-AE/','viewer/coefficient_explorer/','viewer/knowledge_explorer/','viewer/ae_es_bridge/'))) and (x.count('/')<=4 or x.startswith('viewer/modules/'))]
# avoid old reports and html snapshot at module supplementary if user-facing menus only: keep selected core
paths=[x for x in paths if x in ['viewer/index.html','viewer/launch/index.html','viewer/coefficient_explorer/index.html','viewer/knowledge_explorer/index.html','viewer/ae_es_bridge/index.html','viewer/base/LIT-AE/index.html','viewer/base/lit-es-viewer/index.html'] or re.fullmatch('viewer/modules/M0[1-6]\\.html',x)]
for path in sorted(set(paths)):
 s=(ROOT/path).read_text(encoding='utf-8');soup=BeautifulSoup(s,'html.parser')
 for junk in soup(['script','style','svg']):junk.decompose()
 # Navigation/controls
 for tag in soup.find_all(['button','option','summary','a','label','h1','h2','h3']):
  t=tag.get_text(' ',strip=True)
  if not t or len(t)>100 or re.fullmatch(r'[-+0-9. ]+',t):continue
  token=(path,tag.name,t)
  if token in seenmenu:continue
  seenmenu.add(token)
  category='menu' if tag.name in ['button','a','summary','option'] else 'heading_label'
  domid=tag.get('id') or tag.get('data-q') or tag.get('data-faq') or tag.get('for') or ''
  menus.append([f'MENU_{len(menus)+1:04d}',category,path,tag.name+(('#'+domid) if domid else ''),t,t,'Visible UI navigation/selection/label','rc3 actual HTML','REVIEW','HIGH' if ('授業H・I・J' in t or 'よくある質問' in t) else 'NORMAL',''])
 # Fixed explanatory texts from explicit noninteractive elements only
 for tag in soup.find_all(['p','small','caption','li','th','td']):
  if tag.find(['button','a','select','option','script']):continue
  t=tag.get_text(' ',strip=True)
  if not t or len(t)>185 or len(t)<9 or re.fullmatch(r'[\d,.% :/]+',t):continue
  token=(path,t)
  if token in seenmsg:continue
  seenmsg.add(token)
  messages.append([f'MSG_{len(messages)+1:04d}','fixed_text',path,tag.name+(('#'+tag.get('id')) if tag.get('id') else ''),t,t,'Static explanation/help or fixed table cell','rc3 actual HTML','REVIEW','HIGH' if any(q in t for q in ['未承認','欠測','NULL','原単位','FAQ']) else 'NORMAL','Only fixed HTML text; JS runtime messages inventoried separately'])
 # explicit placeholders and aria labels
 for tag in soup.find_all(attrs={'placeholder':True}):
  t=tag.get('placeholder','').strip()
  if t: messages.append([f'MSG_{len(messages)+1:04d}','placeholder',path,tag.name,t,t,'Input placeholder','rc3 actual HTML','REVIEW','NORMAL',''])
# Flag previously misplaced UI copy: in rc4 this is changed to sidebar but extracted rc4 after patch
for row in menus:
 if row[2]=='viewer/modules/M06.html' and row[4]=='よくある質問': row[9]='HIGH';row[10]='rc4: moved into left frame in place of original H/I/J section'
# fixed messages from critical state strings in runtime JS: sample source-preserving regex; curated from existing JS exact snippets
for path in ['viewer/shell.js','viewer/kc_adapter/content_ui.js','viewer/kc_adapter/c9_deep_view.js','viewer/kc_adapter/dynamic_graph.js']:
 p=ROOT/path
 if not p.exists(): continue
 s=p.read_text(encoding='utf-8')
 seq=re.findall(r'(?<![\\w])(?:["\'`])([^"\'`\\n]{9,100})(?:["\'`])',s)
 for q in seq:
  if not re.search('[ぁ-んァ-ン一-龥]',q) or any(v in q for v in ['${','</','<div','<span','function','https:']):continue
  t=(path,q)
  if t in seenmsg:continue
  seenmsg.add(t)
  messages.append([f'MSG_{len(messages)+1:04d}','runtime_literal',path,'JS literal',q,q,'Runtime UI/notice candidate; some strings may be internal','rc3 JS source','REVIEW','NORMAL','Needs human confirmation of actual display path'])
# Guarantee no private assessment values in dictionaries; static UI only
for filename,data in [('TECHNICAL_TERMS.csv',terms),('MENU_ITEMS.csv',menus),('FIXED_MESSAGES.csv',messages)]:
 with (ROOT/filename).open('w',encoding='utf-8-sig',newline='') as f:
  w=csv.writer(f);w.writerow(header);w.writerows(data)
# review HTML, locally rendered by server, no write back
viewdir=VIEW/'review_dictionary';viewdir.mkdir(exist_ok=True)
for f in ['TECHNICAL_TERMS.csv','MENU_ITEMS.csv','FIXED_MESSAGES.csv']:
 shutil.copy2(ROOT/f,viewdir/f)
# JSON for offline app (not dynamic fetch CSV)
content=json.dumps({'technical':terms,'menu':menus,'message':messages},ensure_ascii=False,separators=(',',':')).replace('</','<\\/')
idx='''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>LIT 表示辞書・凍結前レビュー</title><style>body{margin:0;font:14px/1.6 -apple-system,BlinkMacSystemFont,"Noto Sans JP",sans-serif;color:#1c353c;background:#f5f8f8}header{background:#174c45;color:white;padding:18px 5vw}h1{font-size:23px;margin:0}main{padding:20px 3vw;max-width:1600px;margin:auto}.card{background:white;border:1px solid #d5e3e5;border-radius:10px;padding:16px;margin:14px 0}.controls{display:flex;flex-wrap:wrap;gap:12px;align-items:center}button,input,select{border:1px solid #b9cacc;border-radius:7px;padding:9px;font:inherit;background:white}button{cursor:pointer}button[aria-pressed=true]{background:#174c45;color:white}.tablewrap{overflow:auto;max-height:68vh}table{border-collapse:collapse;min-width:1080px;width:100%;font-size:12px}th,td{text-align:left;vertical-align:top;padding:7px;border-bottom:1px solid #e5eeee;max-width:370px;overflow-wrap:anywhere}th{background:#e7f0f0;position:sticky;top:0}tr:hover{background:#f0f6f6}.sub{color:#506977}.hi{color:#8c480e;font-weight:700}.count{font-variant-numeric:tabular-nums}a{color:#106176}.scroll{overflow-x:auto}</style></head><body><header><h1>LIT 表示辞書｜凍結前レビュー</h1><div>専門用語・メニュー項目・固定メッセージ／rc4候補、科学的採用ではない</div></header><main><div class="card"><p>rc3実コードから抽出した表示テキストと既存表示用語辞書v0.2を照合しています。<strong>既存コード内の全ての動的文言を網羅したとは限りません。</strong> CSVまたはExcelの「proposed_text」「review_status」を編集して検収してください。ここでの検索や表示操作はViewerの文字列を変更しません。</p><div class="controls"><button id="technical" aria-pressed="true">専門用語</button><button id="menu">メニュー・見出し</button><button id="message">固定メッセージ</button><input id="search" placeholder="表示語・ファイル名・状態で検索" style="min-width:300px"><select id="priority"><option value="">優先度すべて</option><option>HIGH</option><option>NORMAL</option></select><span class="count" id="counter"></span></div><p class="sub" id="links"></p></div><div class="card tablewrap"><table><thead><tr><th>ID</th><th>場所</th><th>現在の表示</th><th>提案表示</th><th>説明・状態</th><th>優先</th></tr></thead><tbody id="rows"></tbody></table></div><p><a href="../index.html">ES Viewerへ戻る</a> ／ <a href="../launch/index.html">AE・ES統合起動画面へ</a></p></main><script>const DATA=__DATA__;let active='technical';const $=s=>document.getElementById(s);function escape(s){return String(s??'').replace(/[&<>\"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));}function draw(){let q=$('search').value.toLowerCase(),pr=$('priority').value;let arr=DATA[active].filter(x=>(!pr||x[9]===pr)&&(!q||[x[0],x[2],x[4],x[5],x[8]].join(' ').toLowerCase().includes(q)));$('counter').textContent=arr.length+' / '+DATA[active].length+' 件';$('rows').innerHTML=arr.map(x=>'<tr><td>'+escape(x[0])+'</td><td>'+escape(x[2])+'<div class="sub">'+escape(x[3])+'</div></td><td>'+escape(x[4])+'</td><td>'+escape(x[5])+'</td><td>'+escape(x[6])+'<div class="sub">'+escape(x[8])+'</div></td><td class="'+(x[9]==='HIGH'?'hi':'')+'">'+escape(x[9])+'</td></tr>').join('');let link={technical:'TECHNICAL_TERMS.csv',menu:'MENU_ITEMS.csv',message:'FIXED_MESSAGES.csv'}[active];$('links').innerHTML='<a download href="'+link+'">この辞書をCSVで開く</a>';for(let k of Object.keys(DATA))$(k).setAttribute('aria-pressed',String(k===active));}for(let k of ['technical','menu','message'])$(k).onclick=()=>{active=k;draw()};$('search').oninput=draw;$('priority').onchange=draw;draw();</script></body></html>'''.replace('__DATA__',content)
(viewdir/'index.html').write_text(idx,encoding='utf-8')
# Review/acceptance and provenance
summary={'run_id':'LIT-P3-I65-DICTIONARY-RC4-20261228','parent':'LIT-P3-ISSUE65-UX-LAUNCH-v1.0-rc3_20261228_PRIVATE.zip','parent_sha256':sha(SRC.read_bytes()),'records':{'technical':len(terms),'menu':len(menus),'message':len(messages)},'m06_left_panel_replaced':True,'right_duplicate_removed':True,'new_default_launcher':False,'review_status':'DRAFT_REVIEW_REQUIRED','scientific_adoption':'HOLD'}
(ROOT/'DICTIONARY_SUMMARY.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
# dictionary assets in root for ZIP, plus review guide
review='''# LIT 表示辞書 v1.0 — 研究責任者回読のお願い（rc4）\n\n既存表示用語辞書v0.2の93行を上書きせず継承し、rc3現物のHTML/一部JSからメニュー・見出し・固定文言を抽出。元の語義と科学的採用を変更しない。全件未承認（REVIEW）。専門用語のうち追加15項目は明示的に「技術追加候補」である。コード生成により抽出したメッセージは、**全て実画面に出る保証なし**。\n\n1. /review_dictionary/index.html を開き検索・画面別確認。必要なら同じフォルダのCSV、または別添XLSXで提案表示と審査状態を編集。\n2. 最優先：境界（AE15/ES16）、単位・ストック/フロー、欠測NULL、未承認、C9実データ系譜、M02地域名/M05景観名称/U01系列、M06左FAQと右欄の重複解消、統合起動画面。\n3. 判定：APPROVE（表示採用）/REVISE（要修正）/KEEP（既存維持）/HOLD（科学・根拠確認）のいずれかをレビューシートの review_status に入れる。レビュー結果を承認されるまでデータ/分類/評価/原本DBへの自動変更はしない。\n4. M06は左の「授業H・I・Jに対応する問い」を6件の「よくある質問」に置換し、右の重複FAQ一覧を削除。質問選択、ルール回答、出典・科学的未承認は継続。\n5. 統合起動画面はユーザー試用PASS済み。標準 /index.html は変更しない。\n\n凍結条件：辞書確認→表示修正の再検収→正式DB/GUIレシート記録との整合→研究責任者の明示的 G3 凍結判断。G4-B元AEの空間ずれは研究HOLD・非阻害。\n'''
(ROOT/'REVIEW_GUIDE.md').write_text(review,encoding='utf-8')
# Difference audit
created={str(x.relative_to(ROOT)).replace('\\','/'):sha(x.read_bytes()) for x in ROOT.rglob('*') if x.is_file() and (str(x.relative_to(ROOT)).replace('\\','/') in original or str(x.relative_to(ROOT)).replace('\\','/').startswith('viewer/'))}
changed=[x for x in original if x in created and original[x]!=created[x]]
added=[x for x in created if x not in original]
removed=[x for x in original if x not in created]
assert changed==['viewer/modules/M06.html'],changed
assert not removed
summary['changed']=changed;summary['added']=added;summary['removed']=removed
(ROOT/'DICTIONARY_SUMMARY.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding='utf-8')
print('counts',summary['records'],'diff',changed,added)
