import fs from 'node:fs';import assert from 'node:assert/strict';import {installRoadPriceDiagnostic} from './roadprice-diagnostic-v021.mjs';
class El {constructor(tag){this.tagName=tag;this.children=[];this.value='';this.style={}} append(...a){this.children.push(...a)} remove(){this.removed=true}}
global.document={createElement:x=>new El(x)};
const manifest=JSON.parse(fs.readFileSync(process.argv[2],'utf8'));let sources={},layers={},updates=[];
const map={loaded:()=>true,getSource:id=>sources[id],getLayer:id=>layers[id],addSource(id,obj){sources[id]={...obj,updateImage(o){updates.push(o);Object.assign(this,o)}}},addLayer(x){layers[x.id]=x},addControl(c){this.panel=c.onAdd()},removeLayer(id){delete layers[id]},removeSource(id){delete sources[id]}};
const control=installRoadPriceDiagnostic(map,manifest,'./private_diagnostics');assert.equal(Object.keys(sources).length,1);assert.equal(sources[Object.keys(sources)[0]].url,'./private_diagnostics/diagnostic_t050_e09.png');
const selects=map.panel.children.filter(e=>e.tagName==='label').map(e=>e.children[0]);assert.equal(selects.length,2);
for(const row of manifest.scenario_assets){selects[0].value=String(row.distance_m);selects[1].value=String(row.shift_m);selects[0].onchange();assert.ok(updates.at(-1).url.endsWith(row.file))}
assert.throws(()=>installRoadPriceDiagnostic(map,manifest,'./private_diagnostics'));control.onRemove();assert.equal(Object.keys(sources).length,0);assert.equal(Object.keys(layers).length,0);console.log(JSON.stringify({status:'PASS',scenarios:manifest.scenario_assets.length,cleanup:true,duplicate_control_rejected:true,live_browser:false}));
