/* LIT C8.1: evidence-level-aware selectable lineage graph. Zero database writes. */
(()=>{'use strict';
const svg=document.querySelector('#knowledge-graph-section svg');if(!svg)return;
const edges=svg.querySelector('#edges'),nodes=svg.querySelector('#nodes');
const status=document.getElementById('c81-graph-status'), detail=document.getElementById('c81-node-detail');
const currentBtn=document.getElementById('c81-current'),overviewBtn=document.getElementById('c81-overview');
const ns='http://www.w3.org/2000/svg';let payload=null,mode='selected';
const labels={CODE_PATH_CONFIRMED:'コード経路確認済',DOWNSTREAM_CONFIRMED_UPSTREAM_HOLD:'下流確認・上流HOLD',NO_EMITTED_RESULT:'最終出力なし'};
function elem(tag,attrs,txt){const x=document.createElementNS(ns,tag);Object.entries(attrs||{}).forEach(([k,v])=>x.setAttribute(k,String(v)));if(txt!==undefined)x.textContent=txt;return x}
function clear(){edges.replaceChildren();nodes.replaceChildren()}
function node(id,x,y,title,subtitle,kind,description){
 const colors={known:['#e1f2ee','#418575'],candidate:['#fff3df','#c3914a'],hold:['#fbebe7','#bb866f']};const [fill,stroke]=colors[kind];
 const g=elem('g',{role:'button',tabindex:0,'aria-label':title+' '+subtitle,'data-node-id':id,style:'cursor:pointer'});
 g.append(elem('rect',{x,y,width:235,height:68,rx:11,fill,stroke,'stroke-width':1.5}));
 const t=elem('text',{x:x+13,y:y+26,'font-size':15,'font-weight':600,fill:'#243a46'});t.textContent=title.length>24?title.slice(0,23)+'…':title;g.append(t);
 const subt=elem('text',{x:x+13,y:y+49,'font-size':12,fill:'#435d67'});subt.textContent=subtitle.length>27?subtitle.slice(0,26)+'…':subtitle;g.append(subt);
 g.append(elem('title',{},title+' — '+subtitle));
 const action=()=>{detail.textContent=description;for(const old of nodes.querySelectorAll('rect'))old.setAttribute('stroke-width','1.5');g.querySelector('rect').setAttribute('stroke-width','3')};
 g.addEventListener('click',action);g.addEventListener('keydown',ev=>{if(ev.key==='Enter'||ev.key===' '){ev.preventDefault();action()}});
 nodes.append(g);return {id,x,y,w:235,h:68};
}
function link(a,b,verified){const x1=a.x+a.w,y1=a.y+a.h/2,x2=b.x,y2=b.y+b.h/2;
 edges.append(elem('path',{d:`M${x1} ${y1} C${x1+50} ${y1},${x2-50} ${y2},${x2} ${y2}`,fill:'none',stroke:verified?'#438a7d':'#b98542','stroke-width':2.5,...(!verified?{'stroke-dasharray':'8 6'}:{})}));}
function draw(){if(!payload||mode!=='selected')return;clear();const {series:r,related,grade,module}=payload;
 svg.setAttribute('aria-label',r.series+' の証拠別来歴。参照候補は未検証。');
 const a=node('selected',20,196,'選択系列',r.series,'known',r.label+' / '+r.indicator+'。Viewer '+module+' の選択Context。');
 const b=node('code',312,75,'既存計算経路',r.source+' / '+(r.rule||'未記載'),'known','D1g根拠：'+(labels[grade]||grade)+'。この記録は歴史的な個別Run IDの証明ではありません。');
 const c=node('indicator',312,307,'評価指標',r.indicator,'known','Phase3基本指標 '+r.indicator+'。係数の科学的承認は行われていません。');
 const d=node('evidence',645,34,'コード証拠',labels[grade]||grade,grade==='CODE_PATH_CONFIRMED'?'known':'candidate',grade==='CODE_PATH_CONFIRMED'?'D1gに実計算のコード経路の証拠があります。':'コードの証拠範囲は限定的です。上流依存または最終出力にHOLDがあります。');
 const names=related.map(x=>x.phase2_metric_id);
 const listing=names.length?names.slice(0,2).join('・')+(names.length>2?` 他${names.length-2}件`:''):'候補なし';
 const e=node('phase2',645,166,'Phase2景観参考',listing,'candidate','D1fの意味的参考候補 '+names.length+' 件：'+(names.join(' / ')||'なし')+'。正式な実入力の計算依存は0件です。');
 const f=node('run',645,287,'Value / Rule / Run','歴史的ID：HOLD','hold','選択系列に対する既存Value/Rule/Runの行別対応は未検証。遡及的にIDを作りません。');
 const h=node('decision',645,399,'科学的判断','NOT_APPROVED','hold','係数採用・景観意味・科学妥当性の正式決定は未承認です。');
 link(a,b,true);link(a,c,true);link(b,d,grade==='CODE_PATH_CONFIRMED');link(a,e,false);link(c,f,false);link(c,h,false);
 status.textContent=r.series+' ｜ '+(labels[grade]||grade)+' ｜ 景観参考 '+related.length+'件 ｜ 正式連結0';
 detail.textContent='ノードをクリックすると根拠・HOLDの内容を確認できます。緑は公開記録の実在、橙破線は意味的参考／未認証を示します。';
 currentBtn.setAttribute('aria-pressed','true');overviewBtn.setAttribute('aria-pressed','false');
}
function overview(){mode='overview';status.textContent='全体構成（固定アーキテクチャ参考図）';
 document.getElementById('c81-current').setAttribute('aria-pressed','false');overviewBtn.setAttribute('aria-pressed','true');
 // Reuse the original C5/C6 diagram as a separate, explicitly labeled overview.
 // The initial SVG shapes are stored on startup and replaced only when asked.
 edges.replaceChildren(...overviewEdges.map(x=>x.cloneNode(true)));nodes.replaceChildren(...overviewNodes.map(x=>x.cloneNode(true)));
 detail.textContent='M01～M06共通の全体構成図です。評価系列に連動する来歴は「選択系列の来歴」で表示します。';
}
const overviewEdges=[...edges.children].map(x=>x.cloneNode(true)),overviewNodes=[...nodes.children].map(x=>x.cloneNode(true));
document.addEventListener('lit:c8-series',ev=>{payload=ev.detail;if(mode==='selected')draw()});
currentBtn.addEventListener('click',()=>{mode='selected';draw()});overviewBtn.addEventListener('click',overview);
currentBtn.setAttribute('aria-pressed','true');overviewBtn.setAttribute('aria-pressed','false');
})();
