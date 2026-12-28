/* LIT C7 — read-only original SQLite relationship display. Nothing written to DB. */
(()=>{'use strict';
  const context=document.body.dataset.c7View||'knowledge';
  const style=document.createElement('style');style.textContent=`
  .c7-panel{border:1px solid #cbd9df;border-radius:12px;background:#fff;padding:17px;margin:15px 0;color:#284050}
  .c7-panel h2{margin:0 0 12px;font-size:17px}
  .c7-status{padding:10px 12px;background:#fff5e9;border-left:3px solid #b68b45;font-size:13px;line-height:1.6}
  .c7-meta{display:flex;gap:14px;flex-wrap:wrap;color:#596f7a;font-size:12px;margin:12px 0}
  .c7-grid{display:flex;gap:7px;overflow-x:auto;padding:10px 0;align-items:stretch}
  .c7-stage{border:1px solid #97c4b7;background:#eef7f5;border-radius:7px;min-width:128px;max-width:190px;padding:11px;font-size:12px;word-break:break-word}
  .c7-arrow{display:flex;align-items:center;color:#5f897e;flex:none}
  .c7-list{max-height:310px;overflow:auto;border:1px solid #e1e7eb;border-radius:8px;margin-top:10px}
  .c7-list table{border-collapse:collapse;width:100%;font-size:12px}
  .c7-list td,.c7-list th{padding:8px 10px;border-bottom:1px solid #e4ecf0;vertical-align:top;text-align:left}
  .c7-list td{word-break:break-word}.c7-count{font-weight:700}
  .c7-label{font-size:13px;color:#334d5e;display:block;margin-top:12px}
  `;document.head.appendChild(style);
  const box=document.createElement('section');box.className='c7-panel';
  box.innerHTML='<h2>原本SQLiteの検証済み来歴（C7 Read Adapter）</h2><div class="c7-status" role="status">接続状態を確認中…</div><div class="c7-meta"></div><div class="c7-content"></div>';
  const section=document.querySelector('main');if(section){const children=section.querySelectorAll('section');
    if(context==='coefficient'&&children.length>=3){children[2].insertAdjacentElement('afterend',box)}else section.appendChild(box)}
  const status=box.querySelector('.c7-status'), meta=box.querySelector('.c7-meta'),content=box.querySelector('.c7-content');
  let snapshot=null;
  function make(tag,txt){const x=document.createElement(tag);x.textContent=String(txt??'未確認');return x}
  function putStatus(t){status.textContent=t}
  const allowable=new Set(['evaluation_items','coefficient_definitions','coefficient_values','calculation_rules','applicability_rules','coefficient_lineage','source_observations','source_artifacts','data_sources']);
  const byid=new Map(),adj=new Map();
  function initIndex(){byid.clear();adj.clear();for(const n of snapshot.nodes){if(allowable.has(n.type))byid.set(n.id,n)}for(const e of snapshot.edges){if(e.evidence_status==='DB_JOIN_VERIFIED'&&byid.has(e.from)&&byid.has(e.to)){
      if(!adj.has(e.from))adj.set(e.from,[]);adj.get(e.from).push(e)}}}
  function summary(){meta.replaceChildren();['原単位定義','係数値','原本証拠リンク'].forEach((v,i)=>{const x=make('span',v+': '+[snapshot.counts.coefficients,snapshot.counts.values,snapshot.counts.edges][i]);meta.append(x)})}
  function getItems(){let filter='';if(context==='coefficient'){
    const sel=document.getElementById('series'),series=sel&&sel.value;
    const embedded=document.getElementById('records');if(embedded&&series){try{const rows=JSON.parse(embedded.textContent).rows;filter=(rows.find(x=>x.series===series)||{}).indicator||''}catch(_){}}
  }else{const query=new URLSearchParams(location.search);const g=query.get('group');if(['EC','PR','EN'].includes(g))filter=g+'-'}
    return [...byid.values()].filter(n=>n.type==='evaluation_items'&&(!filter||n.key===filter||n.key.startsWith(filter)))}
  function children(n){return (adj.get(n.id)||[]).map(e=>byid.get(e.to)).filter(Boolean)}
  function flatGraph(item){let seen=new Set(),queue=[item],result=[];
    while(queue.length&&result.length<120){let n=queue.shift();if(seen.has(n.id))continue;seen.add(n.id);result.push(n);queue.push(...children(n))}return result}
  function draw(){if(!snapshot)return;content.replaceChildren();const items=getItems();
    if(!items.length){putStatus('原本登録済み。ただし現在の評価系列と原本item_idの厳密な対応は未認証です。推定して連結しません。');return}
    putStatus('原本の版・SHA・SQLite整合を検査済み。DB内の参照キーで結合できる関係のみ表示。科学的採用および旧A05結果行との結合はHOLDです。');
    const chosen=items[0],graph=flatGraph(chosen);
    const stages=['evaluation_items','coefficient_definitions','coefficient_values','calculation_rules','source_observations','data_sources'];
    const labels={'evaluation_items':'評価指標','coefficient_definitions':'原単位定義','coefficient_values':'登録値','calculation_rules':'計算式','source_observations':'観測','data_sources':'出典'};
    const flow=document.createElement('div');flow.className='c7-grid';
    for(let i=0;i<stages.length;i++){if(i){const ar=make('span','→');ar.className='c7-arrow';flow.append(ar)}
      const nodes=graph.filter(x=>x.type===stages[i]);const card=document.createElement('div');card.className='c7-stage';card.append(make('strong',labels[stages[i]]));card.append(make('div',nodes.length+' 件（'+(nodes[0]?.key||'未確認')+'）'));flow.append(card)}
    content.append(flow);const label=make('div','確認済みDB内関係（厳密なID結合）');label.className='c7-label';content.append(label);
    const wrap=document.createElement('div');wrap.className='c7-list';const table=document.createElement('table');const head=document.createElement('thead');const th=document.createElement('tr');['起点','関係','参照先','参照状態'].forEach(x=>th.append(make('th',x)));head.append(th);table.append(head);
    const body=document.createElement('tbody');let shown=0;for(const n of graph){for(const e of adj.get(n.id)||[]){if(!graph.some(x=>x.id===e.to))continue;const row=document.createElement('tr');[n.id,e.relation,e.to,'DB_JOIN_VERIFIED（科学承認とは別）'].forEach(v=>row.append(make('td',v)));body.append(row);shown++;}}
    table.append(body);wrap.append(table);content.append(wrap);content.append(make('p','DB内リンク '+shown+' 件。地域別適用、外部DB間対応、歴史的Runの立証は対象外です。'));
  }
  fetch('../kc_adapter/verified_snapshot.json',{cache:'no-store'}).then(r=>{if(!r.ok)throw new Error('not installed');return r.json()}).then(d=>{
    if(d.schema_version!=='LIT-C7-READONLY-1'||d.phase3_sha256!=='a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85'||!d.verified_original_sha||d.scientific_acceptance!=='NOT_ATTESTED')throw new Error('unverified snapshot rejected');
    snapshot=d;initIndex();summary();draw();
    if(context==='coefficient')for(const id of ['indicator','series','search']){const el=document.getElementById(id);if(el){el.addEventListener('change',()=>queueMicrotask(draw));el.addEventListener('input',()=>queueMicrotask(draw))}}
  }).catch(()=>putStatus('原本SQLiteはまだこのViewerに接続されていません。既存36系列の参考グラフはそのまま利用可能です。Macの固定版DBからRead Adapterを実行した場合のみ証拠付きリンクを表示します。'));
})();
