/* Exercise the compiled DOM in both modes, including events and isolation. */
const assert=require("node:assert/strict"), fs=require("node:fs"), vm=require("node:vm");
const names="payload dataset window fit heat-scale grid-mode edition edition-note g27-link scatter-note scatter variance-note variance grid-note grid heat-title heat-note heat selection-status selected evidence lineage".split(" ");
class Node {
  constructor(tag){this.tagName=tag;this.style={};this.children=[];this.attrs={};this.events={};this.value="";}
  append(...nodes){this.children.push(...nodes);if(this.tagName==="select"&&!this.value&&nodes.length)this.value=nodes[0].value}
  replaceChildren(...nodes){this.children=[];if(this.tagName==="select")this.value="";this.append(...nodes)}
  setAttribute(k,v){this.attrs[k]=String(v)}
  getAttribute(k){return this.attrs[k]??null}
  addEventListener(k,f){this.events[k]=f}
}
function load(file,priv){
  const html=fs.readFileSync(file,"utf8");
  const scripts=[...html.matchAll(/<script(?: [^>]*)?>([\s\S]*?)<\/script>/g)];
  assert.equal(scripts.length,2);
  const h=require("node:crypto").createHash("sha256").update(scripts[1][1]).digest("base64");
  assert.ok(html.includes("sha256-"+h)&&html.includes("connect-src 'none'"));
  const els={};
  for(const name of names)els[name]=new Node(["dataset","window","fit","heat-scale","grid-mode"].includes(name)?"select":"div");
  els["fit"].value="CENTER";els["heat-scale"].value="RAW";els["grid-mode"].value="CLASS";
  function flat(nodes){return nodes.flatMap(n=>[n,...flat(n.children)])}
  const doc={getElementById:id=>els[id],createElement:t=>new Node(t),createElementNS:(_,t)=>new Node(t),
    querySelectorAll:sel=>{assert.equal(sel,"[data-item]");return flat(Object.values(els)).filter(n=>n.attrs["data-item"])}};
  els.payload.textContent=scripts[0][1];const payload=JSON.parse(scripts[0][1]);
  const ctx={document:doc};vm.createContext(ctx);vm.runInContext(scripts[1][1],ctx);
  const bridge=ctx.LITEmbeddingExplorer;
  assert.equal(typeof bridge.getRawEmbedding,priv?"function":"undefined");
  assert.equal(bridge.listDatasets().length,priv?13:7);
  assert.equal(els.grid.children.length,priv?96:6);
  assert.equal(els.heat.children.length,priv?96:6);
  assert.equal(els.heat.children[0].children[1].children.length,priv?64:8);
  const events=[];const unsubscribe=bridge.onSelectionChange(x=>events.push(x));
  const circle=els.scatter.children[0].children.find(n=>n.tagName==="circle");
  circle.events.keydown({key:"Enter",preventDefault(){}});
  assert.equal(events.length,1);
  assert.equal(els.grid.children[0].attrs["aria-pressed"],"true");
  assert.equal(els.heat.children[0].attrs["aria-pressed"],"true");
  assert.equal(els.selected.children[2].children.length,priv?64:8);
  assert.equal(events[0].cell_id,priv?"Q1_UNION-C001":null);
  assert.ok(els.evidence.children.some(x=>x.children.some(c=>String(c.textContent).includes("主張ID 未確認"))));
  els.heat.children[1].events.click();
  assert.equal(els.grid.children[1].attrs["aria-pressed"],"true");
  els.grid.children[2].events.click();
  assert.equal(els.heat.children[2].attrs["aria-pressed"],"true");
  const group=els.dataset.value,window=els.window.value;
  assert.equal(bridge.getPCAVariance(group,window,"CENTER").state,"MEASURED");
  assert.equal(bridge.getWindowSummary(group,"Q3_B1"),null);
  if(priv){
    assert.equal(bridge.getRawEmbedding(events[0]).length,64);
    assert.equal(bridge.resolveContext({dataset_id:group,window_id:window,grid_id:"G7_NATIVE_DERIVED_10M",
      selected_cell_id:"Q1_UNION-C001"},group,window).selected_cell_id,"Q1_UNION-C001");
  }
  assert.equal(bridge.resolveContext({grid_id:"FOREIGN",selected_cell_id:"Q1_UNION-C001"},group,window).selected_cell_id,null);
  const r=bridge.getPCAVariance(group,window,"CENTER").effective_rank;
  els["heat-scale"].value="AXIS_ZSCORE";els["heat-scale"].events.change();
  assert.equal(bridge.getPCAVariance(group,window,"CENTER").effective_rank,r);
  assert.equal(els.heat.children[2].attrs["aria-pressed"],"true");
  els.fit.value="ZSCORE";els.fit.events.change();
  assert.notEqual(bridge.getPCAVariance(group,window,"ZSCORE").effective_rank,r);
  els["grid-mode"].value="PC3";els["grid-mode"].events.change();
  assert.ok(els.grid.children.every(x=>x.attrs["aria-label"].includes("PC3")));
  if(priv){
    els.window.value="Q1_A";els.window.events.change();
    assert.equal(els.grid.children.length,64);
    assert.ok(els.grid.children.every(n=>n.attrs["aria-pressed"]==="false"));
  }
  els.dataset.value="Q1_NO_CONTEXT_BLIND_CONTROL";els.dataset.events.change();
  assert.ok(els.scatter.children[0].textContent.includes("COLLAPSE"));
  assert.equal(els.grid.children[0].textContent,"—");
  els.dataset.value="Q3_TARGET_HIDDEN_GEO_CONTEXT";els.dataset.events.change();
  els.window.value="Q3_B4";els.window.events.change();
  assert.equal(els.grid.children.length,priv?64:4);
  els.grid.children[0].events.click();
  assert.equal(els.heat.children[0].attrs["aria-pressed"],"true");
  assert.equal(bridge.requestSelection("Q1_VISIBLE_NEIGHBOR","Q3_B4","bogus"),null);
  unsubscribe();
  return payload.collections.length;
}
const count=load(process.argv[2],false);
if(process.argv[3])assert.equal(load(process.argv[3],true),13);
assert.equal(count,7);
console.log("PASS: public/private DOM, keyboard and mouse selection, bidirectional linking, API isolation, PCA/collapse and mask switches");
