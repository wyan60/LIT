/* C9: evidence-only physical SQLite explorer, loaded by both independent workspaces. */
(()=>{'use strict';
 const main=document.querySelector('main');if(!main)return;
 const mode=document.body.dataset.c7View||'knowledge',box=document.createElement('section');box.id='c9-deep';
 box.innerHTML='<h2>C9 正式SQLiteからの読取専用来歴</h2><p id="c9-status" role="status">原本接続状態を照合中…</p><div id="c9-content"></div>';
 box.style.cssText='border:1px solid #bad0d0;background:#fff;border-radius:11px;margin:15px 0;padding:18px';
 const anchor=document.querySelector('#c8-content');if(anchor)anchor.insertAdjacentElement('afterend',box);else main.appendChild(box);
 const status=box.querySelector('#c9-status'),content=box.querySelector('#c9-content');
 const h=document.createElement('style');h.textContent='#c9-deep table{border-collapse:collapse;width:100%;font-size:12px}#c9-deep td,#c9-deep th{padding:8px;border-bottom:1px solid #ddd;vertical-align:top;text-align:left;overflow-wrap:anywhere}#c9-deep th{background:#edf4f4}#c9-deep button{border:1px solid #aac3bd;border-radius:5px;padding:4px 9px;background:#f7fbfb}#c9-deep .warn{color:#925d22}#c9-deep .pass{color:#176858}#c9-deep .c9-scroll{max-height:440px;overflow:auto}';document.head.appendChild(h);
 const allowed=['evaluation_items','coefficient_definitions','coefficient_values','calculation_rules','applicability_rules','coefficient_lineage','source_observations','source_artifacts','data_sources'];
 let dataset=null,byid=new Map(),adj=new Map();
 function el(tag,text){let e=document.createElement(tag);if(text!==undefined)e.textContent=String(text??'未記載');return e}
 function selected(){
  if(mode==='coefficient')return document.querySelector('#c8-content select')?.value||document.getElementById('indicator')?.value||'';
  const series=document.querySelector('#c8-content select')?.value;
  return dataset?.series_to_indicator?.[series]||series||'';
 }
 function rowsFor(item){const root=byid.get('evaluation_items:'+item);if(!root)return[];let q=[root.id],seen=new Set(),arr=[];while(q.length){const id=q.shift();if(seen.has(id))continue;seen.add(id);const n=byid.get(id);if(n)arr.push(n);for(const e of adj.get(id)||[])q.push(e.to);if(arr.length>5000)break;}return arr}
 function render(){if(!dataset)return;let item=selected();content.replaceChildren();const nodes=rowsFor(item);
  if(!nodes.length){status.textContent='原本接続済み。ただし選択した系列／指標からの厳密な内部関係は未認証です。';return;}
  const counts={};nodes.forEach(n=>counts[n.type]=(counts[n.type]||0)+1);
  status.textContent='正式原本のSHAと内部キーを照合済み：'+item+' ／ '+nodes.length+'ノード。科学採用・旧A05 RunはHOLD。';status.className='pass';
  const summary=el('p','内部参照：'+allowed.map(t=>t+' '+(counts[t]||0)).join(' ／ '));content.append(summary);
  const select=el('select');for(const t of allowed){const opt=el('option',t+' ('+(counts[t]||0)+')');opt.value=t;select.append(opt)}
  const label=el('label','表示するデータ種別：');label.append(select);content.append(label);
  const details=el('pre','ノードを選択すると原本レコードの列とIDを表示します（科学的承認ではありません）。');details.style.cssText='white-space:pre-wrap;overflow-wrap:anywhere;max-height:260px;overflow:auto;font-size:12px';
  const wrap=el('div');wrap.className='c9-scroll';const table=el('table');wrap.append(table);content.append(wrap);content.append(details);
  function update(){table.replaceChildren();const head=el('tr');['正式DB内部ID','種別','主要値・関数','内部参照'].forEach(x=>head.append(el('th',x)));table.append(head);
    nodes.filter(n=>n.type===select.value).forEach(n=>{const tr=el('tr'),a=n.attributes||{};
      const field=a.value??a.formula??a.name_ja??a.title??a.variable_name??a.class_code??'';
      const btn=el('button',n.key);btn.type='button';btn.addEventListener('click',()=>{details.textContent=JSON.stringify({id:n.id,evidence_status:n.evidence_status,attributes:a,outgoing_links:adj.get(n.id)||[]},null,2)});
      const td=el('td');td.append(btn);tr.append(td,el('td',n.type),el('td',field),el('td',(adj.get(n.id)||[]).length+' links'));table.append(tr)});
  }select.addEventListener('change',update);update();
 }
 fetch('../kc_adapter/verified_snapshot.json',{cache:'no-store'}).then(r=>{if(!r.ok)throw Error('NO_LOCAL_VERIFIED_SQLITE');return r.json()}).then(d=>{
  if(d.schema_version!=='LIT-C7-READONLY-1'||d.phase3_sha256!=='a9c5c3e2278859d9ecb6aa5ee634205aef9749fd4947ea624eb6784fcbd9dc85'||d.verified_original_sha!==true||d.scientific_acceptance!=='NOT_ATTESTED'||d.historical_a05_run_binding!=='HOLD')throw Error('REJECT_UNVERIFIED_SNAPSHOT');
  if(!Array.isArray(d.nodes)||!Array.isArray(d.edges)||d.nodes.some(n=>!allowed.includes(n.type)))throw Error('SCHEMA_REJECT');
  dataset=d;const catalog=document.querySelector('#c8-content');const select=catalog?.querySelector('select');
  if(mode==='knowledge'){
   // Use only explicit, catalog-recorded D1g series->indicator mapping; never infer Value/Run association.
   fetch('../kc_adapter/public_catalog_v1.json',{cache:'no-store'}).then(r=>r.json()).then(c=>{
    if(c.schema!=='LIT-C8-PUBLIC-CATALOG-1'||c.cross_db_binding_count!==0)throw Error('UNTRUSTED_CATALOG');
    dataset.series_to_indicator=Object.fromEntries(c.series.map(x=>[x.series,x.indicator]));render();
   }).catch(()=>{status.textContent='系列→指標の公開台帳が未検証のため、系列別結合を保留。';});
  }else render();
  d.nodes.forEach(n=>byid.set(n.id,n));d.edges.filter(x=>x.evidence_status==='DB_JOIN_VERIFIED'&&byid.has(x.from)&&byid.has(x.to)).forEach(e=>{if(!adj.has(e.from))adj.set(e.from,[]);adj.get(e.from).push(e)});
  // render again after indexes ready
  if(mode==='coefficient')render();
  const update=()=>queueMicrotask(render);
  if(select){select.addEventListener('change',update);select.addEventListener('input',update)}
  if(mode==='coefficient'){const old=document.getElementById('indicator');old?.addEventListener('change',update)}
 }).catch(()=>{status.className='warn';status.textContent='正式SQLite原本はこの実行環境で未接続（またはSHA/整合検査HOLD）。C8.1公開台帳は引き続き利用できます。';});
})();