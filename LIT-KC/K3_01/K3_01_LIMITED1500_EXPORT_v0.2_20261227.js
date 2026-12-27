// LIT K3-01 v0.2 | limited cell-data research export, 2026-12-27
// Research-director gate: LIMITED_MAX_1500_EXPORT_AUTHORIZED.
// S06 2017 AE Fine15 + PCA PC2/5/10 + Sentinel-2 NDVI only.
// No model fitting, no modification of image assets, no full export.
var ROOT = 'projects/japan-landscape/assets/';
var AE_ID = ROOT+'LIT-P1-03e_Fujisawa_Landscape_5_10_15_10m_v01';
var PC_ID = ROOT+'C10_Fujisawa_AE2017_PCA15_LocalFit';
var S2_ID = ROOT+'C10_Fujisawa_S2_2017_L1C_Median10B';
var GRID = [10,0,354260,0,-10,3919300];
var P = ee.Projection('EPSG:32654', GRID);
var ROI = ee.Geometry.Rectangle([354260,3915280,358570,3919300],'EPSG:32654',false);
var CODES = [1,2,11,12,21,22,30,40,50,60,71,72,80,91,92];
var MAX_EXPORT_ROWS = 1500;
var SEED = 20261227;
var ENABLE_LIMITED_EXPORT = true; // Explicit director authorization for bounded sample ONLY.
var ae = ee.Image(AE_ID).select('Fine15');
var pc = ee.Image(PC_ID).select(['PC2','PC5','PC10']);
var s2 = ee.Image(S2_ID);
var ndvi = s2.normalizedDifference(['B8','B4']).rename('NDVI');
var allowed = ae.remap(CODES,CODES.map(function(){return 1;}),0).eq(1);
var valid = ae.mask().and(allowed).and(pc.mask().reduce(ee.Reducer.min()))
  .and(ndvi.mask()).unmask(0).gt(0);
var xy = ee.Image.pixelCoordinates(P);
var col = xy.select('x').toInt32().rename('col');
var row = xy.select('y').toInt32().rename('row');
var gridId = row.multiply(431).add(col).toInt32().rename('grid_id');
var xc = col.toDouble().add(0.5).multiply(10).add(354260).rename('x_center_m');
var yc = row.toDouble().add(0.5).multiply(-10).add(3919300).rename('y_center_m');
var img = ee.Image.cat([row,col,gridId,xc,yc,
  ae.toInt16().rename('Fine15'),pc.toDouble(),ndvi.toDouble()])
  .updateMask(valid);
var fullCount=ee.Image.constant(1).rename('n').updateMask(valid).reduceRegion({
  reducer:ee.Reducer.count(),geometry:ROI,crs:'EPSG:32654',
  crsTransform:GRID,maxPixels:1e8,tileScale:4
}).get('n');
print('K3-01 full valid count expected 167245 (read only)',fullCount);
print('Sources AE / PCA / S2',AE_ID,PC_ID,S2_ID);
// Random sample is a *pilot quality audit*, not a spatial CV split.
// sample() numPixels is approximate; limit() is an absolute upper bound.
var sample = img.sample({
  region:ROI,projection:P,numPixels:1500,seed:SEED,
  geometries:false,tileScale:8,dropNulls:true
}).limit(MAX_EXPORT_ROWS);
sample = sample.map(function(f) {
 return f.set({
   source_year:2017,
   target_role:'NDVI_INTERMEDIATE_OBSERVATION',
   grid_contract:'EPSG32654_10m_431x402_v01',
   sample_seed:SEED,
   extraction_status:'DIAGNOSTIC_UNAPPROVED',
   export_scope:'LIMITED_SAMPLE_MAX1500',
   ae_asset_id:AE_ID,
   pc_asset_id:PC_ID,
   s2_asset_id:S2_ID
 });
});
var sampleN=sample.size();
var distinctN=sample.aggregate_count_distinct('grid_id');
print('Pilot rows (<=1500)',sampleN);
print('Pilot distinct grid_id',distinctN);
print('Pilot id duplicates',ee.Number(sampleN).subtract(distinctN));
print('Pilot distribution by Fine15',sample.aggregate_histogram('Fine15'));
print('Pilot 5 rows',sample.limit(5));
var selectors=['row','col','grid_id','x_center_m','y_center_m','Fine15',
  'PC2','PC5','PC10','NDVI','source_year','target_role','grid_contract',
  'sample_seed','extraction_status','export_scope',
  'ae_asset_id','pc_asset_id','s2_asset_id'];
if (ENABLE_LIMITED_EXPORT) {
 Export.table.toDrive({
   collection:sample,
   description:'LIT_K3_01_2017_10m_LIMITED1500_v0_2',
   fileNamePrefix:'LIT_K3_01_2017_10m_LIMITED1500_v0_2',
   fileFormat:'CSV',selectors:selectors
 });
}
// Do NOT run spatial cross-validation, fit any Formula, infer carbon density,
// or grant scientific approval from this limited sample.
