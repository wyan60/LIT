const assert=require("node:assert/strict"),fs=require("node:fs"),vm=require("node:vm"),crypto=require("node:crypto");
const html=fs.readFileSync(process.argv[2],"utf8");
const pieces=[...html.matchAll(/<script(?: [^>]*)?>([\s\S]*?)<\/script>/g)];
assert.equal(pieces.length,2);
assert.ok(html.includes("sha256-"+crypto.createHash("sha256").update(pieces[1][1]).digest("base64")));
const data=JSON.parse(pieces[0][1]);
for(const key of ["uid","affine","coordinates","raw_embedding","latent"])assert.ok(!pieces[0][1].includes('"'+key+'"'));
class Element{
 constructor(){this.children=[];this.events={};this.value="";}
 append(...children){this.children.push(...children);if(!this.value&&children[0]?.textContent)this.value=children[0].textContent}
 replaceChildren(){this.children=[];this.value=""}
 addEventListener(k,f){this.events[k]=f}
}
const target=Object.fromEntries(["data","dataset","population","scale","metrics"].map(k=>[k,new Element()]));
target.data.textContent=pieces[0][1];
const ctx={document:{getElementById:k=>target[k],createElement:()=>new Element()}};
vm.createContext(ctx);vm.runInContext(pieces[1][1],ctx);
assert.equal(ctx.LITEmbeddingExplorer.getRawEmbedding,undefined);
assert.equal(target.metrics.children.length,10);
target.population.value="HELDOUT_SAFE";target.scale.value="ZSCORE";target.scale.events.change();
assert.equal(target.metrics.children.length,10);
assert.ok(ctx.LITEmbeddingExplorer.getPCAVariance("AE_RAW64","HELDOUT_SAFE","ZSCORE").every(x=>Number(x.n)===6360));
if(data.manifest.n_inferred===0)assert.ok(!ctx.LITEmbeddingExplorer.listDatasets().includes("GEO_Q1"));
console.log("PASS viewer switch, CSP digest, exact heldout count, and public payload boundary");
