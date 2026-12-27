// LIT K3-05 v0.2 — 2017 NDVI / AE PCA / existing C11 Terrain
// GEE read-only aggregation; exports 100 CORRELATION ROWS only, no 10m cell records.
var root='projects/japan-landscape/assets/';
var ae=ee.Image(root+'LIT-P1-03e_Fujisawa_Landscape_5_10_15_10m_v01').select('Fine15');
var pc=ee.Image(root+'C10_Fujisawa_AE2017_PCA15_LocalFit').select(['PC2','PC5','PC10']).toDouble();
var s2=ee.Image(root+'C10_Fujisawa_S2_2017_L1C_Median10B');
var ndvi=s2.normalizedDifference(['B8','B4']).rename('NDVI').toDouble();
var terrain32=ee.Image(root+'C11_Terrain32_T1b_90_10m');
// C11 32-band order: Elevation/Slope/Eastness/Northness followed
// by (TPI, Relief, ElevationSD, SlopeSD) at 25/50/100/150/200/300/500m.
var tBands=['b1','b2','b9','b17','b29','b10','b18','b30','b11','b19','b31'];
var tNames=['Elevation','Slope','TPI_50','TPI_150','TPI_500','Relief_50',
'Relief_150','Relief_500','ElevationSD_50','ElevationSD_150','ElevationSD_500'];
var terr=terrain32.select(tBands,tNames).toDouble();
var codes=[1,2,11,12,21,22,30,40,50,60,71,72,80,91,92];
var valid=ae.remap(codes,codes.map(function(){return 1;}),0).eq(1);
var source=ee.Image.cat([ndvi,pc,terr]);
var clean=source.updateMask(valid).updateMask(terr.neq(-9999).reduce(ee.Reducer.min()))
 .updateMask(source.mask().reduce(ee.Reducer.min()));
var roi=ee.Geometry.Rectangle([354260,3915280,358570,3919300],'EPSG:32654',false);
var grid=[10,0,354260,0,-10,3919300];
var targets=['NDVI','PC2','PC5','PC10'];
var allNames=targets.concat(tNames);
var imgBands=[];
function add(im,name){imgBands.push(im.rename(name));}
add(ee.Image.constant(1).toDouble().updateMask(clean.select('NDVI').mask()),'n');
allNames.forEach(function(n){var v=clean.select(n);add(v,'s_'+n);add(v.multiply(v),'q_'+n);});
var pairs=[];
// Include NDVI vs PCA and inter-PCA correlations (6 pairs).
for(var i=0;i<targets.length;i++){for(var j=i+1;j<targets.length;j++){
 var a=targets[i],b=targets[j],k=a+'__'+b;
 pairs.push({a:a,b:b,k:k});
 add(clean.select(a).multiply(clean.select(b)),'xy_'+k);
}}
targets.forEach(function(a){tNames.forEach(function(b){
 var key=a+'__'+b;pairs.push({a:a,b:b,k:key});
 add(clean.select(a).multiply(clean.select(b)),'xy_'+key);
});});
var moments=ee.Image.cat(imgBands);
function makeTable(label,restrict){
 var extra=restrict?clean.select('NDVI').gte(0.4).and(clean.select('NDVI').lte(0.6)):ee.Image.constant(1);
 var d=ee.Dictionary(moments.updateMask(extra).reduceRegion({
  reducer:ee.Reducer.sum(),geometry:roi,crs:'EPSG:32654',
  crsTransform:grid,maxPixels:1e8,tileScale:8
 }));
 var n=ee.Number(d.get('n'));
 return ee.FeatureCollection(pairs.map(function(p){
  var ma=ee.Number(d.get('s_'+p.a)).divide(n),mb=ee.Number(d.get('s_'+p.b)).divide(n);
  var va=ee.Number(d.get('q_'+p.a)).divide(n).subtract(ma.multiply(ma)).max(0);
  var vb=ee.Number(d.get('q_'+p.b)).divide(n).subtract(mb.multiply(mb)).max(0);
  var cov=ee.Number(d.get('xy_'+p.k)).divide(n).subtract(ma.multiply(mb));
  var r=ee.Algorithms.If(va.multiply(vb).gt(0),cov.divide(va.sqrt().multiply(vb.sqrt())),null);
  return ee.Feature(null,{subset:label,target:p.a,terrain:p.b,n:n,
   r_pearson:r,target_mean:ma,terrain_mean:mb,target_sd:va.sqrt(),terrain_sd:vb.sqrt()});
 }));
}
var out=makeTable('all_common_valid',false).merge(makeTable('NDVI_0p4_0p6',true));
print('K3-05 100 correlation rows',out);
print('K3-05 sample sizes',out.filter(ee.Filter.eq('target','NDVI'))
 .filter(ee.Filter.eq('terrain','Elevation')).aggregate_array('n'));
Export.table.toDrive({collection:out,description:'LIT_K3_05_NDVI_AEPCA_TERRAIN_CORR_100_v02',
 fileFormat:'CSV',selectors:['subset','target','terrain','n','r_pearson',
 'target_mean','terrain_mean','target_sd','terrain_sd']});