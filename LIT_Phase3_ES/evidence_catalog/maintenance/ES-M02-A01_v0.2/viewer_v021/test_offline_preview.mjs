import fs from 'node:fs';import vm from 'node:vm';import assert from 'node:assert/strict';
const s=fs.readFileSync(process.argv[2],'utf8'),js=s.split('<script>')[1].split('</script>')[0];const el={distance:{value:'',options:[],append(x){this.options.push(x)}},shift:{value:'',options:[],append(x){this.options.push(x)}},map:{},stats:{}};
vm.runInNewContext(js,{document:{getElementById:id=>el[id],createElement:()=>({})}});
assert.equal(el.distance.options.length,8);assert.equal(el.shift.options.length,5);
let n=0;for(const d of el.distance.options)for(const e of el.shift.options){el.distance.value=d.value;el.shift.value=e.value;el.distance.onchange();assert.ok(el.map.src.startsWith('data:image/png;base64,'));assert.ok(el.stats.textContent.includes('距離＋値余裕'));n++}
console.log(JSON.stringify({scenarios:n,status:'PASS',live_browser:false,method:'Node VM DOM stub'}));
