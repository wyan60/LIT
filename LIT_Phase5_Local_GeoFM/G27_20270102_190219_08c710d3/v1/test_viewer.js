/* Execute the exact inline program with a small in-memory DOM contract. */
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
class Element {
  constructor(tag) { this.tag=tag; this.style={}; this.children=[]; this.events={}; }
  append(...items) { this.children.push(...items); if (this.tag==="select" && this.value===undefined) this.value=items[0].value; }
  replaceChildren() { this.children=[]; }
  addEventListener(name,fn) { this.events[name]=fn; }
}
const names="research-data window-pick relation-pick tile-view quick-metrics class-table relation-count relation-graph trace module-links".split(" ");
const els=Object.fromEntries(names.map(n=>[n,new Element(n.endsWith("pick")?"select":"div")]));
const html=fs.readFileSync(process.argv[2],"utf8");
const scripts=[...html.matchAll(/<script(?: [^>]*)?>([\s\S]*?)<\/script>/g)];
assert.equal(scripts.length,2);
els["research-data"].textContent=scripts[0][1];
const ctx={document:{getElementById:id=>els[id],createElement:tag=>new Element(tag)}};
vm.runInNewContext(scripts[1][1],ctx);
assert.equal(els["window-pick"].children.length,5);
assert.equal(els["class-table"].children.length,3);
assert.equal(els["tile-view"].children.length,6);
assert.equal(els["relation-graph"].children.length,9);
assert.equal(els["trace"].children.length,6);
assert.equal(els["module-links"].children.length,5);
for(const opt of els["window-pick"].children) {
  els["window-pick"].value=opt.value;
  els["window-pick"].events.change();
  assert.equal(els["class-table"].children.length,3);
  assert.equal(els["tile-view"].children.length,opt.value==="Q1_UNION"?6:4);
  assert.equal(els["relation-graph"].children.length,9);
}
els["relation-pick"].value="TEMPORAL_MISMATCH";
els["relation-pick"].events.change();
assert.equal(els["relation-graph"].children.length,1);
els["relation-pick"].value="EVIDENCE_INSUFFICIENT";
els["relation-pick"].events.change();
assert.equal(els["relation-graph"].children.length,2);
els["relation-pick"].value="SHARED_INPUT_CONTEXT";
els["relation-pick"].events.change();
assert.equal(els["relation-graph"].children.length,4);
assert.ok(els["relation-graph"].children.every(x=>x.children[1].href.startsWith("https://github.com/wyan60/LIT/")));
console.log("PASS: DOM interaction contract, all windows, four relation filters, source navigation counts");
