(function () {
  "use strict";
  const $ = id=>document.getElementById(id);
  const data=JSON.parse($("payload").textContent);
  const bridge=createLITEmbeddingBridge(data);
  globalThis.LITEmbeddingExplorer=bridge;
  const PRIVATE=data.access==="LOCAL_TRUSTED_PRIVATE";
  const dataset=$("dataset"), windowPick=$("window"), fit=$("fit"), heat=$("heat-scale"), gridMode=$("grid-mode");
  const contexts={VISIBLE_NEIGHBOR:"可視",TARGET_HIDDEN_GEO_CONTEXT:"GEO",NO_CONTEXT_BLIND_CONTROL:"全遮断"};
  const ns="http://www.w3.org/2000/svg";
  let selected=null;
  function el(tag,t){const a=document.createElement(tag);if(t!==undefined)a.textContent=t;return a}
  function svg(tag,attrs={}){const a=document.createElementNS(ns,tag);for(const [k,v] of Object.entries(attrs))a.setAttribute(k,v);return a}
  function tx(s,x,y,label){const a=svg("text",{x,y,fill:"#49635f","font-size":10});a.textContent=label;s.append(a)}
  function opt(target,v,label){const a=el("option",label);a.value=v;target.append(a)}
  function external(title,url) {
    if(!url.startsWith("https://github.com/wyan60/LIT/"))throw new Error("Unapproved evidence URL");
    const a=el("a",title);a.href=url;return a;
  }
  function current(){return data.collections.find(a=>a.descriptor.dataset_id===dataset.value&&a.descriptor.window_id===windowPick.value)}
  function records(c){return PRIVATE?c.rows:c.macros}
  function key(r){return PRIVATE?r.cell_id:r.macro_id}
  function score(r){return (PRIVATE?r.pc_score:r.pc_macro_mean)[fit.value]}
  function group(r){return PRIVATE?r.local_cluster_id:r.dominant_local_id}
  function values(r){return (PRIVATE?r.components:r.band_means)[heat.value]}
  function tabular(r){return PRIVATE?r.local_rc:r.schematic}
  function num(x){return x===null||x===undefined?"未定義":Number(x).toFixed(4)}
  function heatColor(v,limit){
    const t=Math.min(Math.abs(v)/Math.max(limit,1e-12),1);
    return "hsl("+(v<0?218:20)+" "+(28+41*t)+"% "+(95-51*t)+"%)";
  }
  function chosen(target,r) {
    target.setAttribute("data-item",key(r));
    target.setAttribute("aria-pressed",String(key(r)===selected));
    const click=()=>select(key(r));
    target.addEventListener("click",click);
    if(target.tagName.toLowerCase()==="circle"){
      target.setAttribute("tabindex","0");target.setAttribute("role","button");
      target.addEventListener("keydown",e=>{if(e.key==="Enter"||e.key===" "){e.preventDefault();click()}});
    }
  }
  function select(id){
    if(!bridge.requestSelection(dataset.value,windowPick.value,id))return;
    selected=id;
    document.querySelectorAll("[data-item]").forEach(x=>x.setAttribute("aria-pressed",String(x.getAttribute("data-item")===id)));
    const c=current();detail(c,records(c).find(r=>key(r)===id));
  }
  function axes(){
    const s=svg("svg",{viewBox:"0 0 420 230",role:"group"});
    s.append(svg("path",{d:"M50 20V190H403",fill:"none",stroke:"#a6b9b3"}));
    return s;
  }
  function unset(id,why){$(id).replaceChildren();const p=el("p",why);p.className="empty";$(id).append(p)}
  function scatter(c,rows){
    const r=c.fits[fit.value];
    $("scatter-note").textContent=PRIVATE?"点は中心。色はこの窓内の局所ID。":"点は16中心の平均。色は模式区画の最多ID。";
    if(r.state==="COLLAPSE"){unset("scatter","COLLAPSE — 全中心で分散なし。PCスコアは未定義。");return}
    const scores=rows.map(score);
    const bound=Math.max(1e-8,...scores.flatMap(x=>x.slice(0,2).map(Math.abs)));
    const toX=x=>225+164*x/bound,toY=y=>104-79*y/bound;
    const s=axes();s.setAttribute("aria-label","選択可能なPCA散布図");
    s.append(svg("path",{d:"M225 20V190 M50 104H403",fill:"none",stroke:"#d5e3de"}));
    tx(s,362,213,"PC1");tx(s,9,29,"PC2");tx(s,61,205,(-bound).toPrecision(3));tx(s,326,205,bound.toPrecision(3));
    rows.forEach((row,i)=>{
      const [x,y]=scores[i],p=svg("circle",{cx:toX(x),cy:toY(y),r:PRIVATE?4:7,class:"mark circle"+group(row),
        "aria-label":key(row)+" PC1 "+num(x)+" PC2 "+num(y)});
      chosen(p,row);s.append(p);
    });$("scatter").replaceChildren(s);
  }
  function variance(c){
    const r=c.fits[fit.value];
    $("variance-note").textContent=r.state==="COLLAPSE"?"有効ランク 0。分散比・累積値は未定義。":
      "有効ランク "+r.effective_rank.toFixed(3)+" · 棒=寄与率、点線=寄与率の推移、実線=累積";
    if(r.state==="COLLAPSE"){unset("variance","COLLAPSE");return}
    const s=axes(),sx=i=>65+34*i,sy=v=>190-160*v;
    [0,.25,.5,.75,1].forEach(x=>{tx(s,14,sy(x)+3,(x*100).toFixed(0)+"%")});
    r.variance.forEach((v,i)=>{
      s.append(svg("rect",{x:sx(i)-8,y:sy(v),width:16,height:160*v,fill:"#5aafa0"}));
      tx(s,sx(i)-9,207,String(i+1));
    });
    for(const [line,stroke,dash] of [[r.variance,"#25615a","4 3"],[r.cumulative,"#a35532",""]]){
      const p=svg("polyline",{points:line.map((v,i)=>sx(i)+","+sy(v)).join(" "),fill:"none",stroke,"stroke-width":2});
      if(dash)p.setAttribute("stroke-dasharray",dash);
      s.append(p);
    }
    s.setAttribute("aria-label",r.variance.map((v,i)=>"PC"+(i+1)+" "+(100*v).toFixed(2)+"%").join("、"));
    $("variance").replaceChildren(s);
  }
  function matrix(c,rows){
    const g=$("grid");g.replaceChildren();
    const width=Math.max(...rows.map(r=>tabular(r)[1]))+1;
    g.style.gridTemplateColumns="repeat("+width+", minmax(0,1fr))";
    $("grid-note").textContent=PRIVATE?c.descriptor.shape.join(" × ")+"の窓内相対配置。元座標なし。":
      "4×4中心ごとの模式区画。窓間の位置・クラスタの意味は共有しません。";
    const idx=gridMode.value==="CLASS"?null:Number(gridMode.value.slice(2))-1;
    const limit=idx===null?1:Math.max(1e-8,...rows.map(r=>Math.abs(score(r)?.[idx]??0)));
    rows.forEach(r=>{
      const [i,j]=tabular(r),v=idx===null?group(r):score(r)?.[idx];
      const b=el("button",idx===null?String(v):v===undefined?"—":v.toFixed(1));
      b.type="button";b.setAttribute("aria-label",key(r)+" 行"+(i+1)+" 列"+(j+1)+" "+gridMode.value+" "+num(v));
      if(idx===null)b.className="g"+group(r);else if(v!==undefined)b.style.backgroundColor=heatColor(v,limit);
      chosen(b,r);g.append(b);
    });
  }
  function heatmap(rows){
    const target=$("heat");target.replaceChildren();
    $("heat-title").textContent=PRIVATE?"64D成分ヒートマップ":"成分群ヒートマップ";
    const l=Math.max(1e-8,...rows.flatMap(r=>values(r).map(Math.abs)));
    $("heat-note").textContent=(PRIVATE?"各行は1中心・64成分。":"各行は16中心。8成分ずつ平均した8群。")+" 色域 ±"+l.toPrecision(3)+"。青は負、橙は正。";
    rows.forEach(r=>{
      const b=el("button");b.type="button";b.className="heat-row";b.setAttribute("aria-label",key(r)+" ヒートマップ行");
      const lab=el("span",key(r).split("-").at(-1));lab.className="heat-label";
      const s=el("span");s.className="heat-strip";s.style.gridTemplateColumns="repeat("+values(r).length+",1fr)";
      values(r).forEach((v,i)=>{const m=el("span");m.style.backgroundColor=heatColor(v,l);m.title=(i+1)+" · "+num(v);s.append(m)});
      b.append(lab,s);chosen(b,r);target.append(b);
    });
  }
  function detail(c,row){
    const box=$("selected"),ev=$("evidence");
    box.replaceChildren();ev.replaceChildren();
    if(!row){$("selection-status").textContent="散布図・格子・ヒートマップから選択";return}
    $("selection-status").textContent=key(row)+" · 局所ID "+group(row)+(PRIVATE?" · 中心":" · 16中心の集計");
    const sc=score(row);
    box.append(el("p",sc?sc.map((v,i)=>"PC"+(i+1)+" "+num(v)).join(" / "):"COLLAPSE — PCスコア未定義"));
    const names={terrain:"地形",spectral:"分光",building:"建物",parcels:"農地筆"};
    box.append(el("p",Object.entries(row.supports).map(([k,v])=>names[k]+" "+(PRIVATE?
      ("観測枠 "+(v.observed?"あり":"なし")+" / 使用 "+(v.used?"あり":"なし")):v+"/16")).join(" · ")));
    const list=el("div");list.className="kv";
    values(row).forEach((v,i)=>{const a=el("span",(PRIVATE?"D":"群")+(i+1)+" "+num(v));a.className="value";list.append(a)});
    box.append(list);
    const links=bridge.getEvidenceLinks(c.descriptor.window_id,group(row));
    links.forEach(e=>{
      const p=el("div");p.className="edge";
      p.append(external(e.source_asset_id,e.lineage_uri),el("div",e.relation_kind+" · "+e.evidence_independence+" · "+e.validation_state),
        el("div",e.time_support+" · 主張ID "+(e.knowledge_assertion_id??"未確認")),
        el("div",e.relation_basis+" "+e.limitations));ev.append(p);
    });
  }
  function draw(){
    const c=current(),rs=records(c),d=c.descriptor;
    if(!rs.some(r=>key(r)===selected))selected=null;
    scatter(c,rs);variance(c);matrix(c,rs);heatmap(rs);detail(c,rs.find(r=>key(r)===selected));
    const ln=$("lineage"),t=el("p","Run "+d.source_run_id+" · "+d.fold+" · "+contexts[d.context_mode]+" · "+d.support_type);
    t.className="digest";
    const fp=el("p","checkpoint SHA-256 "+d.checkpoint_id+" / derived SHA-256 "+d.derived_sha);fp.className="digest";
    ln.replaceChildren(t,fp,el("p","観測時点: "+Object.values(d.epoch).map(x=>x??"地形時点未確認").join(" / ")),
      el("p","区分ID名前空間 "+d.partition_label_namespace+" · 技術試験と実ブラウザ検収は別"),
      external("G26の事後Adapter",data.navigation.g26));
  }
  function pickWindow(){selected=null;bridge.requestDataset(dataset.value,windowPick.value);draw()}
  function pickDataset(){
    windowPick.replaceChildren();
    data.collections.filter(c=>c.descriptor.dataset_id===dataset.value)
      .forEach(c=>opt(windowPick,c.descriptor.window_id,c.descriptor.window_id.replaceAll("_"," ")));
    pickWindow();
  }
  const seen=new Set();
  for(const d of bridge.listDatasets()) {
    if(!seen.has(d.dataset_id)){opt(dataset,d.dataset_id,d.fold+" · "+contexts[d.context_mode]);seen.add(d.dataset_id)}
  }
  dataset.value=data.collections.find(c=>c.descriptor.fold==="Q1"&&c.descriptor.context_mode==="TARGET_HIDDEN_GEO_CONTEXT").descriptor.dataset_id;
  dataset.addEventListener("change",pickDataset);windowPick.addEventListener("change",pickWindow);
  [fit,heat,gridMode].forEach(x=>x.addEventListener("change",draw));
  $("edition").textContent=PRIVATE?"G27-E v1.0 · Mac閉域版":"G27-E v1.0 · 集計配布版";
  $("edition-note").textContent=PRIVATE?"保存済み64Dのセル単位表示。原資料・個別値は閉域に保持します。":
    "実測から集計した16中心単位の表示。分類と軸は局所窓ごとに独立しています。";
  $("g27-link").href=data.navigation.g27;
  pickDataset();
})();
