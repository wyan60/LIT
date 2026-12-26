// LIT-VALID G2-04 S02 v0.1 | AE PC1-15 × S2 NDVI, whole ROI and Fine15 classes
// Diagnostic correlations only, NOT biomass/carbon/coefficient assessment.
// Inputs are archived C10 2017 AE PCA15, S2 annual median and LIT AE Fine15.
// No changes to input assets. Optional Drive CSV export; disabled by default.
// GEE execution, observed correlations and statistical acceptance: NOT YET VERIFIED.
// 2017 S2 L1C annual median is not a seasonal time series.
// PC axes/signs are local-fit-dependent and have no assumed ecological labels.
var ROOT = 'projects/japan-landscape/assets/';
var AE_CLASS_ID = ROOT + 'LIT-P1-03e_Fujisawa_Landscape_5_10_15_10m_v01';
var AE_PC_ID = ROOT + 'C10_Fujisawa_AE2017_PCA15_LocalFit';
var S2_ID = ROOT + 'C10_Fujisawa_S2_2017_L1C_Median10B';
var CRS = 'EPSG:32654';
var TRANSFORM = [10, 0, 354260, 0, -10, 3919300];
var ROI = ee.Geometry.Rectangle([
  139.395683041579,35.37085418061849,
  139.44237493611024,35.406400386021225
]);
var EXPORT_CSV = false;
var MIN_VALID = 100; // descriptive safeguards, not a significance threshold
var classLabels = {
  1:'谷戸集落・農地混在型',2:'起伏地住宅混在型',
  11:'施設・道路混在型',12:'大型施設',
  21:'畑作集積型',22:'施設・道路混在型畑作',
  30:'樹林主体',40:'低地水田系',50:'植生混在型畑作',
  60:'施設・住宅混合',71:'斜面樹林優勢型',
  72:'農地混在型樹林',80:'畑主体・建物混在型',
  91:'農住混合型',92:'住宅集積型'
};
var classCodes = [1,2,11,12,21,22,30,40,50,60,71,72,80,91,92];
var pcNames = [];
for(var j=1;j<=15;j++) pcNames.push('PC'+j);
var landscape = ee.Image(AE_CLASS_ID).select('Fine15');
var aePC = ee.Image(AE_PC_ID).select(pcNames);
var s2 = ee.Image(S2_ID);
var ndvi = s2.normalizedDifference(['B8','B4']).rename('NDVI');
var features = aePC.addBands(ndvi).select(pcNames.concat(['NDVI']));
// A common mask across all PC bands and NDVI prevents pairwise sample drift.
var commonMask = features.mask().reduce(ee.Reducer.min());
features = features.updateMask(commonMask);

function rowsForGroup(code) {
  var areaMask = code === 0 ? landscape.mask() : landscape.eq(code).selfMask();
  var x = features.updateMask(areaMask);
  var n = ee.Number(x.select('NDVI').reduceRegion({
    reducer:ee.Reducer.count(),geometry:ROI,crs:CRS,
    crsTransform:TRANSFORM,maxPixels:1e8,tileScale:4
  }).get('NDVI'));
  // center within group, not by the overall ROI mean
  var means = x.reduceRegion({
    reducer:ee.Reducer.mean(),geometry:ROI,crs:CRS,
    crsTransform:TRANSFORM,maxPixels:1e8,tileScale:4
  });
  var meanVector = ee.Image.constant(means.values(pcNames.concat(['NDVI'])))
    .rename(pcNames.concat(['NDVI']));
  var centered = x.subtract(meanVector);
  var covariance = ee.Array(centered.toArray().reduceRegion({
    reducer:ee.Reducer.centeredCovariance(),geometry:ROI,crs:CRS,
    crsTransform:TRANSFORM,maxPixels:1e8,tileScale:4
  }).get('array'));
  var ndviVar = ee.Number(covariance.get([15,15]));
  return ee.FeatureCollection(pcNames.map(function(name, index) {
    var pcVar = ee.Number(covariance.get([index,index]));
    var numerator = ee.Number(covariance.get([index,15]));
    var valid = n.gte(MIN_VALID).and(pcVar.gt(0)).and(ndviVar.gt(0));
    var denom = pcVar.max(1e-30).multiply(ndviVar.max(1e-30)).sqrt();
    var r = ee.Algorithms.If(valid,numerator.divide(denom),null);
    return ee.Feature(null,{
      fine15_code:code,
      class_name:code===0?'全対象エリア':classLabels[code],
      principal_component:name,
      correlation_r:r,
      abs_correlation:ee.Algorithms.If(valid,numerator.divide(denom).abs(),null),
      pair_valid_cells:n,
      min_valid_cells:MIN_VALID,
      observation_year:2017,
      sampling:'common_valid_10m_cells',
      inference:'descriptive_only_not_independent_truth'
    });
  }));
}

var groups = [0].concat(classCodes);
var results = ee.FeatureCollection(groups.map(rowsForGroup)).flatten();
print('G2-04 S02 / all groups × 15 PCs (expected 240 rows):', results);
print('Number of correlation rows', results.size());
print('AE / S2 bands', aePC.bandNames(), s2.bandNames());
print('Whole-ROI correlation table', results.filter(ee.Filter.eq('fine15_code',0)));
print('AE9-1 correlation table',results.filter(ee.Filter.eq('fine15_code',91)));
Map.setOptions('HYBRID');
Map.centerObject(ROI,13);
Map.addLayer(ndvi,{min:0,max:0.85,
  palette:['70452c','e6d98c','83bd65','146b43']},'01 NDVI',true);
Map.addLayer(landscape.remap([1,2,50,72,80,91,92],[1,1,1,1,1,1,1],0)
  .selfMask(),{palette:['f5a623'],opacity:0.4},'02 Mixed landscape',false);

if(EXPORT_CSV){
  Export.table.toDrive({
    collection:results,
    description:'LIT-VALID-G2-04_AE_PC1_15_NDVI_Correlation_2017_v0_1',
    fileFormat:'CSV'
  });
}
// Interpretations:
// * r measures association, not tree-cover accuracy or independent validation.
// * A vegetation-related PC must be interpreted alongside reference classes
//   (AE3/AE7-1), agriculture and settlement patterns, not r alone.
// * 2015 H27 LU and 2017 observations differ in year; no change inference.
// * No thresholds, new woodland areas, EN01/EN02 coefficients or Viewer edits.
