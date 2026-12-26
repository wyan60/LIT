// LIT-VALID-G2-04-S02 v0.2 (2026-12-26)
// FIX: one grouped reduceRegion instead of many reductions inside mapped groups.
// Purpose: descriptive Pearson r of S2 NDVI vs AE PC1-15, whole ROI + 15 AE classes.
// Existing GEE assets read-only; no ES coefficient / carbon / Viewer modifications.
// GEE live execution unverified. v0.1 retained intact as failed historical version.
var ROOT = 'projects/japan-landscape/assets/';
var CLASS_ID = ROOT + 'LIT-P1-03e_Fujisawa_Landscape_5_10_15_10m_v01';
var PC_ID = ROOT + 'C10_Fujisawa_AE2017_PCA15_LocalFit';
var S2_ID = ROOT + 'C10_Fujisawa_S2_2017_L1C_Median10B';
var ROI = ee.Geometry.Rectangle([
  139.395683041579, 35.37085418061849,
  139.44237493611024, 35.406400386021225
]);
var GRID = [10, 0, 354260, 0, -10, 3919300];
var EXPORT_CSV = false;
var MIN_VALID = 100;
var classes = [
  [1,'谷戸集落・農地混在型'],[2,'起伏地住宅混在型'],
  [11,'施設・道路混在型'],[12,'大型施設'],
  [21,'畑作集積型'],[22,'施設・道路混在型畑作'],
  [30,'樹林主体'],[40,'低地水田系'],
  [50,'植生混在型畑作'],[60,'施設・住宅混合'],
  [71,'斜面樹林優勢型'],[72,'農地混在型樹林'],
  [80,'畑主体・建物混在型'],[91,'農住混合型'],
  [92,'住宅集積型']
];
var names=[];
for(var i=1;i<=15;i++) names.push('PC'+i);
var lc=ee.Image(CLASS_ID).select('Fine15');
var pc=ee.Image(PC_ID).select(names);
var s2=ee.Image(S2_ID);
var ndvi=s2.normalizedDifference(['B8','B4']).rename('NDVI');
var both=pc.addBands(ndvi);
var mask=both.mask().reduce(ee.Reducer.min()).and(lc.mask());
var xx=pc.updateMask(mask).toDouble();
var yy=ndvi.updateMask(mask).toDouble();
var pc2=xx.multiply(xx).rename(names.map(function(n){return n+'_sq';}));
var pcxy=xx.multiply(yy).rename(names.map(function(n){return n+'_y';}));
var one=ee.Image.constant(1).rename('valid_n').updateMask(mask).toDouble();
// Order: 15 PC, 15 PC², 15 PC×NDVI, NDVI, NDVI², N, class code.
// 48 sums, class code at zero-based band index 48.
var moments=xx.addBands(pc2).addBands(pcxy)
  .addBands(yy).addBands(yy.multiply(yy).rename('NDVI_sq'))
  .addBands(one).addBands(lc.rename('class_code'))
  .updateMask(mask);
var bandCount=48;
print('Moment bands (expected 49)', moments.bandNames());
var grouped=moments.reduceRegion({
  reducer:ee.Reducer.sum().repeat(bandCount).group({
    groupField:bandCount,groupName:'class_code'
  }),
  geometry:ROI,crs:'EPSG:32654',crsTransform:GRID,
  maxPixels:1e8,tileScale:4
});
var groups=ee.List(grouped.get('groups'));
// For entire ROI combine the same per-class sufficient statistics;
// no new aggregation is performed.
var totals=ee.List(groups.iterate(function(g,previous){
  var x=ee.List(ee.Dictionary(g).get('sum'));
  var prev=ee.List(previous);
  return ee.List.sequence(0,bandCount-1).map(function(k){
    k=ee.Number(k);
    return ee.Number(prev.get(k)).add(ee.Number(x.get(k)));
  });
},ee.List.repeat(0,bandCount)));
var all=ee.Dictionary({class_code:0,sum:totals});
var records=ee.List([all]).cat(groups);

function makeClassRows(record){
  record=ee.Dictionary(record);
  var code=ee.Number(record.get('class_code'));
  var sum=ee.List(record.get('sum'));
  var n=ee.Number(sum.get(47));
  var sy=ee.Number(sum.get(45));
  var sy2=ee.Number(sum.get(46));
  var vy=n.multiply(sy2).subtract(sy.multiply(sy));
  return ee.List.sequence(0,14).map(function(k){
    k=ee.Number(k);
    var sx=ee.Number(sum.get(k));
    var sx2=ee.Number(sum.get(k.add(15)));
    var sxy=ee.Number(sum.get(k.add(30)));
    var vx=n.multiply(sx2).subtract(sx.multiply(sx));
    var cov=n.multiply(sxy).subtract(sx.multiply(sy));
    var usable=n.gte(MIN_VALID).and(vx.gt(0)).and(vy.gt(0));
    var r=cov.divide(vx.max(1e-20).multiply(vy.max(1e-20)).sqrt());
    var label=ee.String(ee.Algorithms.If(code.eq(0),'全対象エリア',
      ee.Dictionary.fromLists(
        classes.map(function(c){return String(c[0]);}),
        classes.map(function(c){return c[1];})
      ).get(code.format())));
    return ee.Feature(null,{
      fine15_code:code,
      class_name:label,
      principal_component:ee.String('PC').cat(k.add(1).format()),
      correlation_r:ee.Algorithms.If(usable,r,null),
      abs_correlation:ee.Algorithms.If(usable,r.abs(),null),
      pair_valid_cells:n,
      valid_for_description:usable,
      source_year:2017,
      method:'Pearson r from grouped raw moments; shared valid-pixel mask'
    });
  });
}
var rows=records.map(makeClassRows).flatten();
var results=ee.FeatureCollection(rows);
print('G2-04 S02 v0.2: 240 rows (if all 15 classes represented)',results);
print('Row count',results.size());
print('Whole ROI',results.filter(ee.Filter.eq('fine15_code',0)));
print('AE9-1',results.filter(ee.Filter.eq('fine15_code',91)));
Map.setOptions('HYBRID');
Map.centerObject(ROI,13);
Map.addLayer(ndvi,{min:0,max:0.85,
  palette:['70452c','e6d98c','83bd65','146b43']},'S2 NDVI 2017',true);
Map.addLayer(lc.remap([1,2,50,72,80,91,92],[1,1,1,1,1,1,1],0)
  .selfMask(),{palette:['f5a623'],opacity:0.4},'Mixed AE candidates',false);
if(EXPORT_CSV){
  Export.table.toDrive({
    collection:results,
    description:'LIT-VALID-G2-04_AE_PC1_15_NDVI_Correlation_2017_v0_2',
    fileFormat:'CSV'
  });
}
// A high correlation does NOT identify trees, canopy area, biomass, or carbon.
// PCA component signs can flip; NDVI captures crops and grass as well as trees.
// 2017 AE/S2 compared within the same 10m evaluation grid.
