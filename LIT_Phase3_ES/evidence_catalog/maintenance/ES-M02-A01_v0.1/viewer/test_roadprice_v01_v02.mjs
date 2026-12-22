/* ES-M02 A01 Viewer dispatch audit v1.0; offline DOM/map stubs, actual archived modules. */
import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {execFileSync} from 'node:child_process';
const inputs=process.argv[2] ?? 'private_inputs';
const unpack=(zip,member)=>execFileSync('unzip',['-p',inputs+'/'+zip,member],{encoding:'utf8'});
class Element{
 constructor(tag){this.tagName=tag;this.style={};this.children=[]}
 append(...els){this.children.push(...els)}
 removeAttribute(p){delete this[p]}
 addEventListener(type,cb){this['event_'+type]=cb}
}
let created=[];
globalThis.document={createElement(tag){let e=new Element(tag);created.push(e);return e;}};
let done='{}';
globalThis.localStorage={getItem(){return done},setItem(key,v){done=v}};
const grid=JSON.parse(unpack('ES_M02_grid_image_audit_20261221.zip','es-m02-grid.geojson'));
assert.equal(grid.features.length,43);
globalThis.fetch=async()=>({ok:true,json:async()=>JSON.parse(JSON.stringify(grid))});
const mkMap=()=>{
 const map={events:{},center:{lng:139.51,lat:35.42},loaded:()=>true,
 getCenter(){return this.center}, addControl(c){c.onAdd()},addSource(){},addLayer(){},getSource(){return {setData(){}}},
 on(event,layer,cb){this.events[event]=cb??layer},off(){}};
 return map;
};
const asModule=async(text)=>import('data:text/javascript;base64,'+Buffer.from(text).toString('base64'));
const parsed=href=>{let u=new URL(href);return {lon:u.searchParams.get('mpx'),lat:u.searchParams.get('mpy')}};
const xy=(p)=>({lon:p.lon.toFixed(6),lat:p.lat.toFixed(6)});
const v1=await asModule(unpack('ES-M02-tool-v0.1.zip','*/roadprice.js'));
let m=mkMap();v1.installRoadPriceControl(m);
let link=created.find(x=>x.tagName==='a');
assert.deepEqual(parsed(link.href),{lon:'139.510000',lat:'35.420000'});
m.center={lng:139.53,lat:35.43};m.events.moveend();
assert.deepEqual(parsed(link.href),{lon:'139.530000',lat:'35.430000'});
created=[];
const v2=await asModule(unpack('ES-M02-grid-v0.2.zip','*/roadprice.js'));
m=mkMap();v2.installRoadPriceControl(m);
await new Promise(resolve=>setImmediate(resolve));
link=created.find(x=>x.tagName==='a');
assert.equal(link.href,undefined);
let tests=0;
for(const f of grid.features){
 const p=f.properties;
 for(const lngLat of [{lng:p.lon+.0007,lat:p.lat+.0003},{lng:p.lon-.0009,lat:p.lat-.0005}]){
  m.events.click({features:[f],lngLat});
  assert.deepEqual(parsed(link.href),xy(p));
  assert.notEqual(parsed(link.href).lon,lngLat.lng.toFixed(6));
  tests++;
 }
}
const mark=created.find(e=>e.textContent==='保存済みにする');
const p=grid.features.at(-1).properties;
mark.onclick();
assert.equal(JSON.parse(done)[p.id].lon,p.lon);
assert.equal(JSON.parse(done)[p.id].lat,p.lat);
console.log(JSON.stringify({v1_display_center_tests:2,v2_click_offset_tests:tests,v2_stored_center_test:1,grid_count:grid.features.length,pass:true,scope:'archived source; no Mac runtime or remote page check'},null,2))
