// LIT-VALID G2-04 S04 v0.1 | H27 land use × AE Fine15 × 2017 S2 NDVI
// First assessment of vegetation diversity within land-use classes.
// No carbon-stock, canopy, biomass, or coefficient estimation.
// REUSE C11 H27 land-use reference raster and LIT Fine15; do not regenerate.
// One unweighted grouped reduction to avoid "Too many concurrent aggregations".
// Run status: GEE real execution pending. Existing assets are read-only.

var ROOT = 'projects/japan-landscape/assets/';
var H27_ID = ROOT + 'C11_H27_LandUse_Reference10m';
var AE_ID = ROOT + 'LIT-P1-03e_Fujisawa_Landscape_5_10_15_10m_v01';
var S2_ID = ROOT + 'C10_Fujisawa_S2_2017_L1C_Median10B';
var CRS = 'EPSG:32654';
var GRID = [10,0,354260,0,-10,3919300];
var ROI = ee.Geometry.Rectangle([354260,3915280,358570,3919300],CRS,false);
var EXPORT_CSV = true; // user workflow: export CSV directly; start Task in GEE
var MIN_N = 30;
var fineCodes = [1,2,11,12,21,22,30,40,50,60,71,72,80,91,92];

var ae = ee.Image(AE_ID).select('Fine15').toInt32();
var rawLU = ee.Image(H27_ID).select([0]);
var lu = rawLU.updateMask(rawLU.gt(0).and(rawLU.neq(65535))
  .and(rawLU.neq(-9999))).divide(100).floor().toInt32().rename('LU');
var s2 = ee.Image(S2_ID);
var ndvi = s2.normalizedDifference(['B8','B4']).rename('NDVI').toDouble();
var allowedAE = ae.remap(fineCodes,fineCodes.map(function(){return 1;}),0).eq(1);
var valid = allowedAE.and(ae.mask()).and(lu.mask()).and(ndvi.mask())
  .and(ndvi.gte(-1)).and(ndvi.lte(1)).unmask(0).gt(0);
var bins = ndvi.multiply(5).floor().clamp(-1,4).add(1)
  .toInt32().rename('NDVI_bin'); // bin=0..5, consistent with S03
var key = lu.multiply(1000).add(ae.multiply(10)).add(bins)
  .rename('LU_AE_NDVI_key').toInt32();
// Moment band order: N, sum(NDVI), sum(NDVI²), key (group at index 3).
// Group key is exactly reversible: LU=floor(key/1000);
// AE=floor((key%1000)/10); NDVI_bin=key%10.
var count = ee.Image.constant(1).rename('N').toDouble();
var momentStack = count.addBands(ndvi.rename('NDVI_sum'))
  .addBands(ndvi.multiply(ndvi).rename('NDVI_sum2'))
  .addBands(key).updateMask(valid);
var reduce = momentStack.reduceRegion({
  reducer: ee.Reducer.sum().unweighted().repeat(3)
    .group({groupField:3,groupName:'key'}),
  geometry:ROI,crs:CRS,crsTransform:GRID,maxPixels:1e8,tileScale:4
});
var groupList = ee.List(ee.Dictionary(reduce).get('groups',ee.List([])));
var binNames = ee.List(['[-1,0)','[0,0.2)','[0.2,0.4)',
  '[0.4,0.6)','[0.6,0.8)','[0.8,1]']);
var profiles = ee.FeatureCollection(groupList.map(function(rec){
  rec=ee.Dictionary(rec);
  var k=ee.Number(rec.get('key'));
  var code=k.divide(1000).floor().toInt();
  var aeCode=k.mod(1000).divide(10).floor().toInt();
  var bin=k.mod(10).toInt();
  var s=ee.List(rec.get('sum'));
  var n=ee.Number(s.get(0));
  var mean=ee.Number(s.get(1)).divide(n);
  var variance=ee.Number(s.get(2)).divide(n).subtract(mean.pow(2)).max(0);
  return ee.Feature(null,{
    h27_lu_code:code,ae_fine15_code:aeCode,ndvi_bin:bin,
    ndvi_bin_label:binNames.get(bin),
    valid_cells:n,cell_area_ha:n.multiply(0.01),
    mean_ndvi:mean,sd_ndvi:variance.sqrt(),
    n_ge_30:n.gte(MIN_N),
    h27_year:2015,ae_year:2017,s2_year:2017,
    method:'10m aligned-center unweighted grouped moments',
    interpretation:'NDVI spectral variation, NOT tree canopy/carbon'
  });
}));
print('S04 populated LU x Fine15 x NDVI-bin groups',profiles.size());
print('S04 total common valid cells',profiles.aggregate_sum('valid_cells'));
print('S04 LU201 residential x AE comparison',
  profiles.filter(ee.Filter.eq('h27_lu_code',201)));
print('S04 LU103/104 forest group',
  profiles.filter(ee.Filter.inList('h27_lu_code',[103,104])));
print('S04 source bands',
  ee.Image(H27_ID).bandNames(),ee.Image(AE_ID).bandNames(),s2.bandNames());

// Visualization for diagnostic inspection; no classification or thresholds applied.
Map.setOptions('HYBRID');
Map.centerObject(ROI,13);
Map.addLayer(ndvi,{min:0,max:0.85,
  palette:['70452c','e6d98c','83bd65','146b43']},
  '01 S2 NDVI 2017',true);
Map.addLayer(lu.eq(201).selfMask(),{palette:['eaa5a0'],opacity:0.45},
  '02 H27 residential 201',false);
Map.addLayer(ae.eq(91).selfMask(),{palette:['ffb62b'],opacity:0.45},
  '03 AE9-1 mixed farmland/residential',false);
// Example: high NDVI inside H27 residential, NOT inferred tree canopy.
Map.addLayer(lu.eq(201).and(ndvi.gte(0.4)).updateMask(valid).selfMask(),
  {palette:['3d8a59']},'04 H27 residential & NDVI>=0.4 (candidate)',false);

if(EXPORT_CSV){
  Export.table.toDrive({
    collection:profiles,
    description:'LIT-VALID-G2-04_H27_AE15_NDVI_CrossTab_2017_v0_1',
    fileFormat:'CSV'
  });
}
// Acceptance checks after CSV retrieval:
// 1) (h27_lu_code, ae_fine15_code, ndvi_bin) unique.
// 2) valid_cells integers, positive; group sum <= S03 common support
//    (H27 missing/2015 vs 2017 and source mask differences may reduce N).
// 3) Compare sums by (H27,AE) with existing C12 crosswalk, but note that
//    the historical C12 table uses a DIFFERENT AE version / valid-mask;
//    do not demand exact equality or infer changes without reconciling.
// 4) This cannot establish tree area, biomass, or omitted CO2.
// 5) H27 2015 and AE/S2 2017 are not contemporaneous.
