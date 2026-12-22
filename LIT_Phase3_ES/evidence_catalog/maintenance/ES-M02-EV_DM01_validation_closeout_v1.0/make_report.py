from pathlib import Path
import html,re,base64,hashlib,json,pandas as pd,xml.etree.ElementTree as ET
D=Path(__file__).resolve().parent;P=D/'private';U=D/'public'
cap={
'01_stock_profiles_PRIVATE.png':'経済ストックと自然資本ストックの型別プロフィール',
'02_production_profiles_PRIVATE.png':'生産6機能の型別プロフィール',
'03_function_basis_PRIVATE.png':'機能対象面積と原単位の適用分母',
'04_environment_support_PRIVATE.png':'環境評価の適用範囲',
'05_GH_sensitivity_PRIVATE.png':'GH50/GH75の分類感度',
'cases_01_PRIVATE.png':'同型内の対照事例・パネル1',
'cases_02_PRIVATE.png':'同型内の対照事例・パネル2',
'cases_03_PRIVATE.png':'同型内の対照事例・パネル3',
'cases_04_PRIVATE.png':'同型内の対照事例・パネル4',
'cases_05_PRIVATE.png':'同型内の対照事例・パネル5',
'distribution_intervals_PRIVATE.png':'価格代理・機能分母の型内分布',
'functional_absence_PRIVATE.png':'対象面積ゼロのポリゴンが占める面積率（誤差率ではない）',
'overview_PRIVATE.png':'32固有ポリゴンの位置',
'01_multiscale_matrix_PRIVATE.png':'集計尺度別の相関構造',
'02_scale_sensitivity_PRIVATE.png':'関係の尺度・GH感度',
'03_class_tradeoffs_PRIVATE.png':'景観型別の実数値比較',
'04_stock_flow_PRIVATE.png':'ストックと吸収・水田生産の別',
'05_support_limits_PRIVATE.png':'旧畑作・事業系電力の適用範囲',
'06_driver_decomposition_PRIVATE.png':'土地当たり生産代理の要因分解',
'stock_flow_cycle.svg':'ストックとフロー循環の概念図',
'01_context_price_PRIVATE.png':'農業機能のあるポリゴンの立地地価分布',
'02_class_agriculture_PRIVATE.png':'農業タイプ別、景観型間の比較',
'03_rates_and_price_PRIVATE.png':'原単位と地価代理の違い',
'04_paddy_rate_selection_PRIVATE.png':'水田の原単位と価格由来限定',
'agriculture_dimensions.svg':'農業機能面積・生産原単位・地価代理の区別'}
figs=pd.read_csv(P/'FIGURE_INDEX_PRIVATE.csv')
private=(P/'REPORT_BODY_JA.md').read_text()+'\n## 9. 28知識候補の詳細索引\n'
ev=pd.read_csv(P/'KNOWLEDGE_EVIDENCE_PRIVATE.csv').fillna('')
for r in ev.itertuples():
 private+=f'### {r.finding_id} {r.theme}\n{r.evidence}\n\n限界：{r.limitations}\n\n次の確認：{r.next_independent_check or "独立資料の取得と人間判断を保留。"}\n\n'
private+='## 10. 保存済み図版原本（4工程・25点）\n図版は元工程のまま再掲。機能分母ゼロ、相関、価格単位は本文の限界を適用する。\n'
for stage,gg in figs.groupby('stage',sort=False):
 private+=f'### {stage} 図版\n'
 for r in gg.itertuples():
  private+=f'![{cap[Path(r.path).name]}]({r.path})\n\n'
private+='## 11. 参照台帳と原報告\nZIP内 source_reports/EV01、EV02、EV03、EV03A は原文と図版を同じ相対配置で保持。原報告に含まれる以前の文言は当時の証跡であり、本総括の人間訂正と保留条件が優先する。STAGE_INDEX.csv、KNOWLEDGE_CANDIDATES.csv、HUMAN_DECISIONS.csv、IMPROVEMENT_QUEUE.csv、VIEWER_REQUIREMENTS.md は public/ に保存。元Private ZIPのファイル名・SHA・元GitHubコミットを参照すれば計算資産を再利用できる。\n'
# Public original explanatory graphic, no numeric/private GIS data.
svg='''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="255" viewBox="0 0 900 255"><rect width="900" height="255" fill="#fff"/><g font-family="sans-serif" text-anchor="middle"><rect x="20" y="27" width="200" height="72" rx="8" fill="#e8f0ed" stroke="#427d68"/><text x="120" y="54" font-size="18">EV01</text><text x="120" y="79" font-size="14">Landscape profiles</text><rect x="240" y="27" width="200" height="72" rx="8" fill="#e8f0ed" stroke="#427d68"/><text x="340" y="54" font-size="18">EV02</text><text x="340" y="79" font-size="14">Within-class contrasts</text><rect x="460" y="27" width="200" height="72" rx="8" fill="#e8f0ed" stroke="#427d68"/><text x="560" y="54" font-size="18">EV03</text><text x="560" y="79" font-size="14">Multi-scale relationships</text><rect x="680" y="27" width="200" height="72" rx="8" fill="#e8f0ed" stroke="#427d68"/><text x="780" y="54" font-size="18">EV03A</text><text x="780" y="79" font-size="14">Agriculture / price</text><path d="M120 99V133H780V99 M340 99V133 M560 99V133 M450 133V152" fill="none" stroke="#5a7770" stroke-width="2"/><rect x="165" y="153" width="570" height="68" rx="8" fill="#e8eefd" stroke="#5c759c"/><text x="450" y="180" font-size="18">Catalog: diagnostic synthesis and human decisions</text><text x="450" y="204" font-size="14">Freeze baselines · preserve evidence · defer independent acceptance</text><text x="450" y="244" font-size="14" fill="#555">EV04 / Viewer design: next step, not executed</text></g></svg>'''
(U/'validation_flow.svg').write_text(svg);ET.fromstring(svg)
public=(U/'TECHNICAL_REPORT_BODY_JA.md').read_text()+'\n![検証総括フロー](validation_flow.svg)\n\n## 知識候補索引\n'
for r in pd.read_csv(U/'KNOWLEDGE_CANDIDATES.csv').fillna('').itertuples():
 public+=f'### {r.finding_id} {r.theme}\n限界：{r.limitation}\n\n確認候補：{r.next_independent_check or "独立資料の取得と人間判断。"}\n\n'
# Complete stand-alone HTML with internal anchors and embedded figures.
def render(md,root):
 parts=[];tab=[];toc=[];embedded=[];seq=0
 def flush():
  if tab:
   parts.append('<div class="tablewrap"><table><thead><tr>'+''.join('<th>'+html.escape(x)+'</th>' for x in tab[0])+'</tr></thead><tbody>'+''.join('<tr>'+''.join('<td>'+html.escape(x)+'</td>' for x in row)+'</tr>' for row in tab[2:])+'</tbody></table></div>');tab.clear()
 for ln in md.splitlines():
  if ln.startswith('|'):tab.append(ln.strip('|').split('|'));continue
  flush()
  if not ln:continue
  if ln.startswith('#'):
   lev=len(ln)-len(ln.lstrip('#'));seq+=1;ident=f'sec-{seq}';s=html.escape(ln[lev:].strip());parts.append(f'<h{lev} id="{ident}">{s}</h{lev}>')
   if lev==2:toc.append(f'<li><a href="#{ident}">{s}</a></li>')
  elif ln.startswith('!['):
   mo=re.fullmatch(r'!\[([^]]*)\]\(([^)]*)\)',ln);assert mo;src=root/mo[2];data=src.read_bytes();mime='image/png' if src.suffix=='.png' else 'image/svg+xml';embedded.append(hashlib.sha256(data).hexdigest())
   parts.append('<figure><img alt="'+html.escape(mo[1],quote=True)+'" src="data:'+mime+';base64,'+base64.b64encode(data).decode()+'"><figcaption>'+html.escape(mo[1])+'</figcaption></figure>')
  elif ln.startswith('- '):parts.append('<p class="bullet">• '+html.escape(ln[2:])+'</p>')
  else:parts.append('<p>'+html.escape(ln)+'</p>')
 flush(); content=''.join(parts);nav='<nav><h2>目次</h2><ul>'+''.join(toc)+'</ul></nav>'
 h='<!doctype html><html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>LIT-ES EV-DM01 検証総括</title><style>body{font-family:system-ui,"Noto Sans CJK JP",sans-serif;color:#25342e;line-height:1.75;max-width:1160px;margin:32px auto;padding:0 24px}h1{font-size:2rem;line-height:1.4;border-bottom:3px solid #397b63;padding-bottom:10px}h2{border-left:5px solid #397b63;padding-left:12px;margin-top:44px}h3{color:#25684e;margin-top:28px}nav{background:#eef5f0;padding:14px 22px;border-radius:8px;margin:22px 0}nav h2{font-size:1rem;margin:0;border:0;padding:0}nav a{color:#25684e}nav ul{columns:2;column-gap:24px;padding-left:22px}table{width:100%;border-collapse:collapse;font-size:.94rem}td,th{text-align:left;border-bottom:1px solid #dce6df;padding:8px 10px;vertical-align:top}th{background:#e9f2ed}.tablewrap{overflow-x:auto;margin:16px 0}p{max-width:108ch}.bullet{margin:8px 0 8px 1em;text-indent:-1em}figure{margin:24px 0 34px}img{width:auto;max-width:100%;height:auto;border:1px solid #e0e7e2}figcaption{color:#51655e;font-size:.93rem;max-width:100%}@media(max-width:620px){body{padding:0 14px}nav ul{columns:1}h1{font-size:1.6rem}}</style></head><body>'+nav+content+'</body></html>'
 (root/'TECHNICAL_REPORT_JA.md').write_text(md);(root/'TECHNICAL_REPORT_JA.html').write_text(h)
 images=re.findall(r'src="data:[^;]+;base64,([^"]+)"',h)
 assert [hashlib.sha256(base64.b64decode(x)).hexdigest() for x in images]==embedded
 for a in re.findall(r'href="#([^"]+)"',h):assert f'id="{a}"' in h
 return {'figures':len(images),'anchors':len(toc),'html_bytes':len(h.encode())}
r={'private':render(private,P),'public':render(public,U)}
assert r['private']['figures']==25 and r['public']['figures']==1
(U/'REPORT_QA.json').write_text(json.dumps(r,indent=2))
print('PASS',json.dumps(r),'embedded figure SHA and internal anchors; actual browser NOT_VERIFIED')
