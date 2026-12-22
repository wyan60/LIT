import fs from 'node:fs';import vm from 'node:vm';import assert from 'node:assert/strict';
const s=fs.readFileSync(process.argv[2],'utf8');const js=s.split('<script>')[1].split('</script>')[0];
const elements={layer:{value:'0',options:[],add(o){this.options.push(o)}},map:{getBoundingClientRect:()=>({left:0,top:0,width:431,height:402})},legend:{},inspect:{}};
vm.runInNewContext(js,{Uint8Array,Float32Array,atob,Option:class{constructor(l,i){this.label=l;this.value=i}},document:{getElementById:id=>elements[id]}});assert.equal(elements.layer.options.length,4);for(let i=0;i<4;i++){elements.layer.value=String(i);elements.layer.onchange();assert.ok(elements.map.src.startsWith('data:image/png;base64,'))}
elements.map.onclick({clientX:215,clientY:201});assert.ok(elements.inspect.textContent.includes('正式価格: 未割当'));console.log(JSON.stringify({status:'PASS',layers:4,click_inspector:true,real_browser:false,js_runtime:'Node VM DOM stub'}));
