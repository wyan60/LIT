/* LIT C8 content integration: public catalog, no inferred link to historical A05 runs. */
(()=>{'use strict';
const context=document.body.dataset.c7View || 'knowledge';
const main=document.querySelector('main');if(!main)return;
const css=document.createElement('style');css.textContent=`
.c8-panel{border:1px solid #ccdfe0;background:#fff;border-radius:11px;padding:17px;margin:15px 0;color:#233e48}
.c8-panel h2{font-size:17px;margin:0 0 10px}.c8-panel h3{font-size:15px;margin:13px 0 7px}
.c8-muted{font-size:12px;color:#526e7a;line-height:1.65}.c8-hold{font-weight:600;color:#95591f}
.c8-tools{display:flex;flex-wrap:wrap;gap:10px;padding:7px 0}.c8-tools label{display:flex;flex-direction:column;gap:3px;font-size:12px;flex:1;min-width:155px}
.c8-tools select,.c8-tools input{padding:8px;background:#fff;border:1px solid #c1d1d6;border-radius:6px;min-width:0;font-size:13px}
.c8-table-scroll{overflow:auto;max-height:380px;border:1px solid #dee9eb;border-radius:7px;margin-top:8px}
.c8-panel table{width:100%;border-collapse:collapse;font-size:12px}.c8-panel th,.c8-panel td{border-bottom:1px solid #e8eeee;padding:9px;text-align:left;vertical-align:top;word-break:break-word}
.c8-panel th{position:sticky;top:0;background:#edf5f5;z-index:1}.c8-panel tr.c8-active{background:#e4f5f0}.c8-panel tr[tabindex]{cursor:pointer}
.c8-summary{display:flex;gap:8px;flex-wrap:wrap}.c8-summary span{border:1px solid #d5e4e2;background:#f4f9f8;padding:7px 12px;border-radius:8px;font-size:13px}
.c8-detail{display:grid;grid-template-columns:190px 1fr;gap:0;margin:12px 0}.c8-detail dt,.c8-detail dd{margin:0;padding:8px;border-bottom:1px solid #e7eeee;font-size:12px;overflow-wrap:anywhere}.c8-detail dt{font-weight:600;background:#f5faf9}
.c8-lineage{display:flex;gap:7px;flex-wrap:wrap;align-items:stretch}.c8-lineage .stage{min-width:150px;flex:1;padding:12px;border-radius:8px;border:1px solid #b5d7ce;background:#f1f8f6;font-size:12px;line-height:1.6}
.c8-lineage .unverified{border:1px dashed #cda46f;background:#fff9ee}.c8-lineage strong{display:block;margin-bottom:4px}.c8-row-link{font-size:12px;color:#126c76}.c8-panel a{color:#11737d}.c8-legend{font-size:12px;color:#5a6d77;margin-top:8px}.c8-source{line-height:1.7;padding:8px;border-bottom:1px solid #eef2f2;font-size:12px}.c8-source small{color:#667}
@media(max-width:650px){.c8-detail{grid-template-columns:1fr}.c8-detail dt{border-bottom:0;padding-bottom:0}}
`;document.head.appendChild(css);
const base='https://github.com/wyan60/LIT/blob/main/';
const holder=document.createElement('section');holder.className='c8-panel';holder.id='c8-content';holder.innerHTML='<h2>既存データと研究証拠（C8）</h2><p class="c8-muted" role="status">公開台帳の参照内容を読み込み中…</p>';
const reference=main.querySelector('section'); if(reference)reference.insertAdjacentElement('afterend',holder);else main.appendChild(holder);
function e(tag,txt,cls){const el=document.createElement(tag);if(txt!==undefined)el.textContent=String(txt);if(cls)el.className=cls;return el}
function clear(el){el.replaceChildren()}
function addLink(where,href,label){const a=e('a',label);a.href=href;a.target='_blank';a.rel='noopener noreferrer';where.appendChild(a);return a}
function sourceRow(v){return v?.source_url||''}
function kv(el,pairs){clear(el);pairs.forEach(([k,v])=>{el.appendChild(e('dt',k));el.appendChild(e('dd',v===null||v===undefined||v===''?'記録なし':v))})}
function stage(flow,title,value,verified){const node=e('div',undefined,'stage'+(verified?'':' unverified'));node.appendChild(e('strong',title));node.appendChild(e('div',value||'未確認'));flow.appendChild(node)}
function buttonRow(tbody,row,cols,action){const tr=e('tr');tr.tabIndex=0;cols.forEach(x=>tr.appendChild(e('td',x==null||x===''?'—':x)));tr.addEventListener('click',()=>action(tr));tr.addEventListener('keydown',ev=>{if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();action(tr)}});tbody.appendChild(tr);return tr}
function regionLabel(v){const map={'14205':'藤沢市','14207':'茅ヶ崎市','14215':'海老名市','14321':'寒川町','14':'神奈川県'};return map[v]||v||'年・地域の登録なし'}
const urls={
  indicators:base+'LIT_Phase3_ES/evidence_catalog/catalog/INDICATOR_CATALOG.csv',
  values:base+'LIT_Phase3_ES/evidence_catalog/catalog/COEFFICIENT_VALUE_REGISTER_BASELINE.csv',
  sources:base+'LIT_Phase3_ES/evidence_catalog/catalog/SOURCE_REGISTER_BASELINE.csv',
  series:base+'LIT-KC/Coefficient_Management_Design_v1.0/D1g_Code_Input_v0.1/D1G_36_CODE_EVIDENCE_VS_CONTEXT.csv',
  context:base+'LIT-KC/Coefficient_Management_Design_v1.0/D1f_Dictionary_Review_v0.1/PHASE2_CONTEXT_CANDIDATES.csv'};
function setupCoefficient(data){
 clear(holder);holder.appendChild(e('h2','C8 原単位の登録内容｜12指標・45登録値'));
 holder.appendChild(e('p','公開台帳の候補値38件・歴史的参照値7件。正式採用値の自動選択は行いません。','c8-hold'));
 const metric=e('div',undefined,'c8-summary');['評価指標 12','登録値 45','参考出典 16','科学承認 0'].forEach(x=>metric.appendChild(e('span',x)));holder.appendChild(metric);
 const controls=e('div',undefined,'c8-tools');holder.appendChild(controls);
 const metricLabel=e('label');metricLabel.appendChild(e('span','評価指標'));const metricSel=e('select');data.items.forEach(i=>{const option=e('option',i.id+'　'+i.name);option.value=i.id;metricSel.appendChild(option)});metricLabel.appendChild(metricSel);controls.appendChild(metricLabel);
 const statusLabel=e('label');statusLabel.appendChild(e('span','値の状態'));const statusSel=e('select');[['','すべて'],['candidate','研究候補'],['legacy','歴史値']].forEach(([v,t])=>{const opt=e('option',t);opt.value=v;statusSel.appendChild(opt)});statusLabel.appendChild(statusSel);controls.appendChild(statusLabel);
 const yearLabel=e('label');yearLabel.appendChild(e('span','年・地域・用途フィルタ'));const search=e('input');search.type='search';search.placeholder='例：2015 / 藤沢市 / forest';yearLabel.appendChild(search);controls.appendChild(yearLabel);
 const header=e('div',undefined,'c8-detail'),tablewrap=e('div',undefined,'c8-table-scroll'),table=e('table');tablewrap.appendChild(table);holder.appendChild(header);holder.appendChild(e('h3','登録済みの値（原本の行番号付き）'));holder.appendChild(tablewrap);
 const flow=e('div',undefined,'c8-lineage');holder.appendChild(e('h3','選択した値の証拠構造'));holder.appendChild(flow);
 const note=e('p','※ 現行ViewerのZ03選択はContext引継ぎです。登録値は地域別候補であり、選択Z03への自動適用・再計算・旧A05のRun結合を意味しません。','c8-muted');holder.appendChild(note);
 let activeItem=null;
 function refresh(){const item=data.items.find(i=>i.id===metricSel.value)||data.items[0];const raw=data.values.filter(x=>x.coefficient_id===item.coefficient_id);const q=search.value.toLowerCase().trim();const visible=raw.filter(x=>(!statusSel.value||x.status===statusSel.value)&&(!q||[x.year,regionLabel(x.region),x.applicability,x.status,x.value].join(' ').toLowerCase().includes(q)));
 const active=visible.find(x=>x.source_row===activeItem?.source_row)||visible[0];activeItem=active;kv(header,[['名称・単位',item.name+' / '+item.unit],['定義の分母',item.denominator],['適用空間',item.scope],['既存値の数',raw.length+'件（検索表示'+visible.length+'件）'],['科学的承認',item.science],['利用上の注意',item.warning]]);
 clear(table);const thead=e('thead'),thr=e('tr');['値','単位','年','地域','状態','用途条件','原本'].forEach(x=>thr.appendChild(e('th',x)));thead.appendChild(thr);table.appendChild(thead);const tbody=e('tbody');table.appendChild(tbody);
 visible.forEach(x=>{const tr=buttonRow(tbody,x,[Number(x.value).toLocaleString('ja-JP',{maximumFractionDigits:9}),item.unit,x.year||'未記載',regionLabel(x.region),x.status,x.applicability||'要確認','第'+(x.source_row-1)+'件'],()=>{activeItem=x;renderFlow(item,x);for(const child of tbody.children)child.classList.remove('c8-active');tr.classList.add('c8-active')});if(x===active)tr.classList.add('c8-active')});renderFlow(item,active);
 }
 function renderFlow(item,x){clear(flow);stage(flow,'評価指標',item.id+' '+item.name,true);stage(flow,'原単位定義',item.coefficient_id,true);stage(flow,'登録値',x?String(x.value)+' / '+x.status:'登録値なし',!!x);stage(flow,'計算式',x?'Rule IDは原CSV該当行を参照':'HOLD',false);stage(flow,'観測・出典','個別値→出典のFK未検証',false);stage(flow,'旧評価Run','HOLD',false);
 if(x){const box=e('p',undefined,'c8-muted');addLink(box,sourceRow(x),'原本CSVの値レコードへ（第'+(x.source_row-1)+'件）');flow.appendChild(box)}else flow.appendChild(e('p','この指標には基準台帳の登録値がありません。0とは異なります。','c8-hold'))}
 function syncOriginal(){const old=document.getElementById('indicator');if(old&&old.value!==metricSel.value){old.value=metricSel.value;old.dispatchEvent(new Event('change',{bubbles:true}))}}
 const prior=document.getElementById('indicator');if(prior){prior.addEventListener('change',()=>{if(prior.value&&prior.value!==metricSel.value){metricSel.value=prior.value;refresh()}})}
 for(const event of ['change','input']){metricSel.addEventListener(event,()=>{refresh();syncOriginal()});statusSel.addEventListener(event,refresh);search.addEventListener(event,refresh)}
 const context=new URLSearchParams(location.search).get('group');if(['EC','PR','EN'].includes(context)){const match=data.items.find(i=>i.id.startsWith(context+'-'));if(match)metricSel.value=match.id}refresh();
 const sourceSection=e('details');sourceSection.appendChild(e('summary','16出典の登録台帳（参考検索・個別値との直接関係は未認定）'));
 data.sources.forEach(s=>{const div=e('div',undefined,'c8-source');div.appendChild(e('span',s.title+'（'+(s.publisher||'発行者未記載')+'） '));if(s.url)addLink(div,s.url,'資料の公開リンク');else div.appendChild(e('small','URL未登録'));sourceSection.appendChild(div)});holder.appendChild(sourceSection);
 const provenance=e('p',undefined,'c8-muted');addLink(provenance,urls.indicators,'指標正本');provenance.append(' ／ ');addLink(provenance,urls.values,'45値正本');provenance.append(' ／ ');addLink(provenance,urls.sources,'16出典正本');holder.appendChild(provenance);
}
function setupKnowledge(data){
 clear(holder);holder.appendChild(e('h2','C8 Knowledge：指標・景観参考変数・検証証拠'));
 const para=e('p','既存36系列のコード経路とPhase2景観指標76組の参考候補を、証拠水準を分けて閲覧します。意味の近さは実計算の入力を証明しません。','c8-hold');holder.appendChild(para);
 const summary=e('div',undefined,'c8-summary');['基本指標 12','評価系列 36','Phase2参考候補 76','正式Cross-DB関係 0'].forEach(x=>summary.appendChild(e('span',x)));holder.appendChild(summary);
 const controls=e('div',undefined,'c8-tools');holder.appendChild(controls);
 const label=e('label');label.appendChild(e('span','評価系列'));const select=e('select');data.series.forEach(r=>{const opt=e('option',r.series+'｜'+r.label);opt.value=r.series;select.appendChild(opt)});label.appendChild(select);controls.appendChild(label);
 const qlabel=e('label');qlabel.appendChild(e('span','系列・景観変数を検索'));const search=e('input');search.type='search';search.placeholder='例：PC / LU_103 / EN01';qlabel.appendChild(search);controls.appendChild(qlabel);
 const detail=e('dl',undefined,'c8-detail');holder.appendChild(detail);
 holder.appendChild(e('h3','関連概念・証拠の経路'));
 const graph=e('div',undefined,'c8-lineage');holder.appendChild(graph);
 const tablewrap=e('div',undefined,'c8-table-scroll'),tbl=e('table'),head=e('thead'),htr=e('tr');['Phase2景観変数','関係区分','計算依存','参照'].forEach(x=>htr.appendChild(e('th',x)));head.appendChild(htr);tbl.appendChild(head);const tbody=e('tbody');tbl.appendChild(tbody);tablewrap.appendChild(tbl);holder.appendChild(e('h3','意味的関連候補（個別に科学的未認定）'));holder.appendChild(tablewrap);
 const codelink=e('p',undefined,'c8-muted');holder.appendChild(codelink);
 const research=e('details');research.appendChild(e('summary','K3-05・G2-04 既往研究と科学的留保'));
 const p1=e('p','NDVI ~ PC2 + PC5 + PC10 はNDVIを中間目的変数とした景観の解釈候補であり、EN01炭素密度の最終推定式ではありません。');research.appendChild(p1);
 const p2=e('p');addLink(p2,'https://github.com/wyan60/LIT/blob/main/LIT-KC/K3_05/Final_Interpretation_v1.0/TECHNICAL_INTERPRETATION_JA.md','K3-05 研究解釈報告');research.appendChild(p2);holder.appendChild(research);
 const mod=new URLSearchParams(location.search).get('module');
 function grade(r){if(r.series==='PR03_NonfacilityResidual')return 'NO_EMITTED_RESULT';if(r.source_family==='A05_27'&&r.indicator.startsWith('EN-'))return 'DOWNSTREAM_CONFIRMED_UPSTREAM_HOLD';if(r.source_family==='A07_A08_9'&&r.indicator==='EN-04')return 'DOWNSTREAM_CONFIRMED_UPSTREAM_HOLD';return 'CODE_PATH_CONFIRMED'}
 function redraw(){const r=data.series.find(x=>x.series===select.value)||data.series[0];const cand=data.phase2_context_candidates.filter(x=>x.series===r.series);const q=search.value.toLowerCase().trim();const visible=cand.filter(x=>!q||[x.phase2_metric_id,r.series,r.label].join(' ').toLowerCase().includes(q));
 kv(detail,[['系列',r.series+'｜'+r.label],['選択モジュール',mod||'Viewer未指定'],['評価指標',r.indicator],['既存コード経路',r.source+' / '+(r.rule||'処理段階未記載')],['コード証拠',grade(r)],['Phase2参考候補',cand.length+'件／実計算入力の証明0件'],['研究的留保',r.note||'用途・原単位・局地精度の審査継続'],['歴史的Value/Rule/Run',r.run||'HOLD']]);
 clear(graph);stage(graph,'評価系列',r.series,true);stage(graph,'既存計算系列',r.source+' ／ '+grade(r),true);stage(graph,'景観参考変数',cand.map(x=>x.phase2_metric_id).join('・')||'なし',false);stage(graph,'評価原単位／Formula','個別Rule・Runへの行別結合HOLD',false);stage(graph,'科学的判断','NOT_APPROVED',false);
 clear(tbody);visible.forEach(x=>buttonRow(tbody,x,[x.phase2_metric_id,'RELATED_CONTEXT_CANDIDATE','NOT_VERIFIED','D1f原典'],()=>{}));
 clear(codelink);addLink(codelink,urls.series,'D1g：36系列コード証拠');codelink.append(' ／ ');addLink(codelink,urls.context,'D1f：76候補原本');
 document.dispatchEvent(new CustomEvent('lit:c8-series',{detail:{series:r,related:cand,grade:grade(r),module:mod||'M01',query:q}}));
 }
 select.addEventListener('change',redraw);search.addEventListener('input',redraw);redraw();
 const meta=e('p','注：Z03はViewerから引き継いだ選択情報であり、既存研究データに当該Z03の独立結果が存在しなければ地域別係数や知識を新たに推定しません。','c8-muted');holder.appendChild(meta);
}
fetch('../kc_adapter/public_catalog_v1.json',{cache:'no-store'}).then(resp=>{if(!resp.ok)throw Error('public catalog unavailable');return resp.json()}).then(data=>{
 if(data.schema!=='LIT-C8-PUBLIC-CATALOG-1'||data.items.length!==12||data.values.length!==45||data.sources.length!==16||data.series.length!==36||data.phase2_context_candidates.length!==76||data.cross_db_binding_count!==0)throw Error('snapshot mismatch');
 if(context==='coefficient')setupCoefficient(data);else setupKnowledge(data);
}).catch(err=>{clear(holder);holder.appendChild(e('h2','C8 公開台帳の読み込み保留'));holder.appendChild(e('p','参照データが読み込めません。既存C7画面は引き続き利用できます。','c8-hold'));});
})();