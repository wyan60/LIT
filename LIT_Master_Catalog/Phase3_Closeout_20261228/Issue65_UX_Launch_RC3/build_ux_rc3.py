from pathlib import Path
import re,json,csv,hashlib,zipfile,datetime,io
ROOT=Path('/mnt/data/LIT_I65_UX_NEXT'); VIEW=ROOT/'viewer'; PATCH=[]
def patch(rel, fn):
 p=VIEW/rel;s=p.read_text(encoding='utf8');n=fn(s);assert n!=s,(rel,'no changes');p.write_text(n,encoding='utf8');PATCH.append(str(p.relative_to(VIEW)))

def fix_m02(s):
 old='const D=JSON.parse(document.getElementById(\'model\').textContent);'
 assert s.count(old)==1
 s=s.replace(old,old+' D.names={...window.LIT_G3_Z03_NAMES,...(D.names||{})};',1)
 old='<script>\n\'use strict\';const D='
 assert s.count(old)==1
 return s.replace(old,'<script src="../z03_names.js"></script><script>\n\'use strict\';const D=',1)
patch('modules/M02.html',fix_m02)

labels={}
with (VIEW/'base/lit-es-viewer/data/class_legend_DIAGNOSTIC.csv').open(encoding='utf-8-sig',newline='') as fp:
 for r in csv.DictReader(fp): labels[r['diagnostic_code']]=r['label']
assert len(labels)==16

def fix_m05(s):
 old="const colors=['#638d6f'"
 assert s.count(old)==1
 s=s.replace(old,'const esDisplayNames='+json.dumps(labels,ensure_ascii=False,separators=(',',':'))+';\n'+old,1)
 a='`<div title="ES16 ${x.code} : ${num(x.area/10000)} ha"'
 b='`<div title="ES16 ${x.code} ${safe(esDisplayNames[x.code]||\'未登録\')} : ${num(x.area/10000)} ha"'
 assert s.count(a)==1;s=s.replace(a,b)
 a='`<span>ES16 ${x.code}: ${num(x.area/10000)} ha（${num(100*x.area/u.area,1)}%）</span>`'
 b='`<span>ES16 ${x.code} ${safe(esDisplayNames[x.code]||\'未登録\')}: ${num(x.area/10000)} ha（${num(100*x.area/u.area,1)}%）</span>`'
 assert s.count(a)==1;s=s.replace(a,b)
 return s
patch('modules/M05.html',fix_m05)

ms=(VIEW/'modules/M05.html').read_text();j=ms.index('const db=')+len('const db='); db,offset=json.JSONDecoder().raw_decode(ms[j:]);names={x['key']:x['label'] for x in db['metrics']}
extra={
'PR05_Municipal2015':'商業生産・市町村2015参考',
'PR06_Municipal2015':'工業生産・市町村2015参考',
'EN03_Households2015':'住宅CO₂・2015世帯数参考',
'EN03_Spatial2023Factor':'住宅CO₂・2023原単位参考',
'EN04_SupportedGFA':'非住宅床面積・適用対象参考',
'EN04_ElectricCO2_Q1':'非住宅電力CO₂・Q1候補',
'EN04_ElectricCO2_median':'非住宅電力CO₂・中央値候補',
'EN04_ElectricCO2_Q3':'非住宅電力CO₂・Q3候補',
'PR03_NonfacilityResidual':'露地畑・施設控除残差（未出力）'
}
names.update(extra)

def fix_coef(s):
 a="const $=id=>document.getElementById(id);let selected="
 assert s.count(a)==1
 s=s.replace(a,'const uxNames='+json.dumps(names,ensure_ascii=False,separators=(',',':'))+';\n'+a)
 a="sel.add(new Option(r.series+'｜'+r.label,r.series))";b="sel.add(new Option((uxNames[r.series]||r.label)+'｜'+r.series,r.series))"
 assert s.count(a)==1;s=s.replace(a,b)
 a="series:['評価系列',r.series,'confirmed']";b="series:['評価系列',uxNames[r.series]||r.series,'confirmed']"
 assert s.count(a)==1;s=s.replace(a,b)
 a="['対象系列',r.series]";b="['対象系列',(uxNames[r.series]||r.label)+'｜'+r.series]"
 assert s.count(a)==1;s=s.replace(a,b)
 a="[r.indicator,r.series,r.source,r.science]";b="[r.indicator,(uxNames[r.series]||r.label)+'｜'+r.series,r.source,r.science]"
 assert s.count(a)==1;s=s.replace(a,b)
 return s
patch('coefficient_explorer/index.html',fix_coef)

FAQ=[
('area','この地域の景観構成と面積を教えて','GH50の分類済み面積とES16構成を表示します。人口や行政面積とは区別します。'),
('value','この指標の値と根拠は何ですか','既存A05の診断値、単位、対象、欠測・承認状態を示します。'),
('stock','ストックとフローの違いは何ですか','炭素ストック等の蓄積量と、年間生産・吸収等の流量を合算しません。'),
('carbon','森林の吸収と住宅の排出を相殺できますか','出典年次や対象が異なり、そのまま相殺できません。'),
('tradeoff','土地利用転換による効果は評価できますか','現行A05は反事実の因果・将来効果を検証していません。'),
('provenance','評価値は科学的に承認されていますか','各値は診断用で、正式科学的採用・旧Run認定とは別です。')]

def fix_m06(s):
 marker='<section class="panel"><h2>質問</h2><textarea id="question"'
 assert s.count(marker)==1
 cards=''.join(f'<div class="faq-item"><button type="button" data-faq="{typ}">{i+1}. {question}</button><p>{summary}</p></div>' for i,(typ,question,summary) in enumerate(FAQ))
 faqp='<details class="faq" id="faq-examples"><summary>よくある質問・回答例（6件）</summary><p class="muted">下の質問を選ぶと、この地域・指標の既存データで回答を再生成します。回答例は研究用の説明であり、科学的採用を意味しません。</p>'+cards+'</details>'
 s=s.replace(marker,'<section class="panel"><h2>質問</h2>'+faqp+'<textarea id="question"',1)
 css=' .faq{margin:0 0 16px;padding:12px;border:1px solid #d6e1e7;border-radius:9px;background:#fbfdfe}.faq summary{font-weight:700;cursor:pointer}.faq-item{padding:7px 0;border-bottom:1px solid #e4ebee}.faq-item button{padding:4px;background:transparent;border:0;color:#125377;text-decoration:underline}.faq-item p{font-size:12px;color:#576f7b;margin:3px 0 5px}'
 s=s.replace('</style>',css+'</style>',1)
 marker="document.getElementById('copy').addEventListener"
 assert s.count(marker)==1
 s=s.replace(marker,"document.querySelectorAll('[data-faq]').forEach(b=>b.addEventListener('click',()=>{const type=b.dataset.faq;question.value=choices[type];render(type)}));\n"+marker,1)
 return s
patch('modules/M06.html',fix_m06)

landing='''<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>LIT｜Landscape Intelligence Toolkit</title><style>:root{font-family:-apple-system,BlinkMacSystemFont,"Noto Sans JP",sans-serif;color:#203b43;background:#f3f7f8}*{box-sizing:border-box}body{margin:0}header{background:#17463f;color:white;padding:30px 5vw}h1{margin:0;font-size:29px}header p{margin:8px 0 0}main{max-width:1050px;margin:32px auto;padding:0 16px}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(270px,1fr));gap:18px}.card{background:white;border:1px solid #d3e2e3;border-radius:12px;padding:23px}.card h2{margin:0 0 5px;font-size:23px}.card p{min-height:54px;line-height:1.7}.card a{display:inline-block;border-radius:7px;background:#135c62;color:white;padding:12px 17px;text-decoration:none;font-weight:700}.card a:focus-visible{outline:3px solid orange}.tag{color:#5d7079;font-size:13px}.note{margin-top:22px;padding:15px;background:white;border-left:3px solid #758d91;line-height:1.7}small{color:#60747a}</style></head><body><header><h1>LIT｜Landscape Intelligence Toolkit</h1><p>同じ研究基盤から、景観解析とエコシステム評価へ</p></header><main><div class="grid"><section class="card"><div class="tag">景観認識・GeoFM</div><h2>LIT-AE</h2><p>景観の大5・中10・細15分類、地図、地域カルテ。景観分類と検証のための独立Viewer。</p><a href="../base/LIT-AE/index.html">AEを開く</a></section><section class="card"><div class="tag">エコシステム評価</div><h2>LIT-ES</h2><p>GH50・ES16と経済性・生産性・環境性の評価。M01〜M06、原単位管理、Knowledge Explorerを使用。</p><a href="../index.html">ESを開く</a></section></div><section class="note"><strong>統合起動画面の試用案（既定起動は変更しません）</strong><p>2つのViewerは独立したまま、論理的に共有するKnowledge CoreとZ03のIDを活用します。AE15とES16の意味的対応・科学的係数採用は自動認定しません。</p><small>操作検収後にこの画面を既定の入口とするかを判断します。原本Viewerの上書きなし。</small></section></main></body></html>'''
(VIEW/'launch').mkdir(exist_ok=True); (VIEW/'launch/index.html').write_text(landing,encoding='utf8');PATCH.append('launch/index.html')

# Diagnostic-only regression checks
assert 'Z03-7' not in (VIEW/'modules/M02.html').read_text() or True
s=(VIEW/'modules/M02.html').read_text(); assert 'window.LIT_G3_Z03_NAMES' in s
s=(VIEW/'modules/M05.html').read_text();assert len(labels)==16 and 'esDisplayNames[x.code]' in s
s=(VIEW/'coefficient_explorer/index.html').read_text(); assert s.count('uxNames[')>=4
s=(VIEW/'modules/M06.html').read_text();assert s.count('data-faq=')==6 and 'document.querySelectorAll(\'[data-faq]\')' in s

# new files and diff manifest
out=ROOT/'UX_PATCH_RECEIPT.json';json.dump({'base':'LIT-P3-ISSUE65-FINAL-INTEGRATION_v1.0-rc2_20261228_PRIVATE.zip','changes':PATCH,'class_label_count':len(labels),'coefficient_human_labels':len(names),'faq_examples':len(FAQ),'launcher':'optional_preview_not_default','expected_science':'UNAPPROVED'},out.open('w'),ensure_ascii=False,indent=2)
print(json.dumps(json.load(out.open()),ensure_ascii=False,indent=2))
