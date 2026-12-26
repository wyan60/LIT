// LIT-VALID-G2-04 v0.1 | AE15 landscape × Sentinel-2 NDVI (2017)
// Purpose: describe vegetation signatures in mixed landscape classes before
//          considering any biomass, carbon stock, or CO2 coefficient.
// Source: C10 Fujisawa S2 2017 L1C annual cloud-filtered median,
//         LIT-P1-03e Fine15 (2017 AE landscape).
// Input assets are read-only. Only an optional CSV export is produced.
// GEE live execution/asset existence: NOT YET VERIFIED in this version.
// No canopy cover, tree biomass, carbon, or missed-ES area is estimated.

var ROOT = 'projects/japan-landscape/assets/';
var AE_ID = ROOT + 'LIT-P1-03e_Fujisawa_Landscape_5_10_15_10m_v01';
var S2_ID = ROOT + 'C10_Fujisawa_S2_2017_L1C_Median10B';
var PC_ID = ROOT + 'C10_Fujisawa_AE2017_PCA15_LocalFit';
var EXPORT_CSV = false;  // Set true after inspecting the Console.
var ROI = ee.Geometry.Rectangle([
  139.395683041579, 35.37085418061849,
  139.44237493611024, 35.406400386021225
]);
var CRS = 'EPSG:32654';
var GRID = [10, 0, 354260, 0, -10, 3919300];

var landscape = ee.Image(AE_ID).select('Fine15');
var s2 = ee.Image(S2_ID);
var pc = ee.Image(PC_ID);  // Visualization only; PCA/NDVI analysis is a later step.
var ndvi = s2.normalizedDifference(['B8', 'B4']).rename('NDVI');
var classes = [
  [1,  '谷戸集落・農地混在型'],
  [2,  '起伏地住宅混在型'],
  [11, '施設・道路混在型'],
  [12, '大型施設'],
  [21, '畑作集積型'],
  [22, '施設・道路混在型畑作'],
  [30, '樹林主体'],
  [40, '低地水田系'],
  [50, '植生混在型畑作'],
  [60, '施設・住宅混合'],
  [71, '斜面樹林優勢型'],
  [72, '農地混在型樹林'],
  [80, '畑主体・建物混在型'],
  [91, '農住混合型'],
  [92, '住宅集積型']
];
var coreMixed = [1, 2, 50, 72, 80, 91, 92];
var reducer = ee.Reducer.mean()
  .combine({reducer2: ee.Reducer.stdDev(), sharedInputs: true})
  .combine({reducer2: ee.Reducer.percentile([10, 50, 90]), sharedInputs: true})
  .combine({reducer2: ee.Reducer.count(), sharedInputs: true});

var result = ee.FeatureCollection(classes.map(function(entry) {
  var classCode = entry[0];
  var classMask = landscape.eq(classCode).selfMask();
  var classCount = ee.Image.constant(1).rename('cells').updateMask(classMask)
    .reduceRegion({
      reducer: ee.Reducer.count(),
      geometry: ROI, crs: CRS, crsTransform: GRID,
      maxPixels: 1e8, tileScale: 4
    }).get('cells');
  var stats = ndvi.updateMask(classMask).reduceRegion({
    reducer: reducer,
    geometry: ROI, crs: CRS, crsTransform: GRID,
    maxPixels: 1e8, tileScale: 4
  });
  var validCount = ee.Number(stats.get('NDVI_count'));
  var n = ee.Number(classCount);
  return ee.Feature(null, {
    fine15_code: classCode,
    label: entry[1],
    ae_class_cells: n,
    ndvi_valid_cells: validCount,
    ndvi_coverage_ratio: ee.Algorithms.If(n.gt(0), validCount.divide(n), null),
    ae_class_area_ha: n.multiply(0.01),
    ndvi_source: S2_ID,
    ae_source: AE_ID,
    observation_year: 2017,
    interpretation: 'NDVI vegetation signature; not tree canopy or biomass'
  }).set(stats);
}));

print('LIT-VALID G2-04 | AE15 × S2 NDVI (2017)', result);
print('Class-cell total (expected ROI/grid = 167245 for original AE mask):',
  result.aggregate_sum('ae_class_cells'));
print('NDVI-valid-cell total:', result.aggregate_sum('ndvi_valid_cells'));
print('Source bands AE/S2/PC:', landscape.bandNames(), s2.bandNames(), pc.bandNames());

Map.setOptions('HYBRID');
Map.centerObject(ROI, 13);
Map.addLayer(ndvi, {
  min: 0, max: 0.85, palette: ['70452c', 'e6d98c', '83bd65', '146b43']
}, '01 S2 NDVI 2017', true);
Map.addLayer(landscape, {min: 1, max: 92}, '02 AE Fine15 codes (diagnostic)', false);
var mixed = landscape.remap(coreMixed,
  coreMixed.map(function() { return 1; }), 0).selfMask();
Map.addLayer(mixed, {palette: ['f5a623'], opacity: 0.4},
  '03 Mixed landscape candidate mask', false);
Map.addLayer(pc, {bands: ['PC1', 'PC2', 'PC3'], min: -0.2, max: 0.2},
  '04 AE PC1-3 (provisional stretch)', false);
Map.addLayer(pc, {bands: ['PC4', 'PC5', 'PC6'], min: -0.15, max: 0.15},
  '05 AE PC4-6 (provisional stretch)', false);

if (EXPORT_CSV) {
  Export.table.toDrive({
    collection: result,
    description: 'LIT-VALID-G2-04_AE15_S2_NDVI_2017_v0_1',
    fileFormat: 'CSV'
  });
}
// Important scientific limitations:
// - S2 NDVI includes crops, grass and trees; it is not a canopy/biomass map.
// - AE PC axes have no pre-assigned vegetation meaning or fixed RGB color meaning.
// - S2 and AE are not independent observations of ecological ground truth.
// - Class-area denominator is the existing 10m grid; valid NDVI sample may differ.
// - No EN01/EN02 coefficient, GIS source, AE class, or ES Viewer is modified.
