// LIT-VALID G2-04 S05 v0.1 — AE-PC2/5/10 RGB and NDVI matched range
// Read-only GEE visualization. Existing assets unchanged.
// RGB channels: R=PC2, G=PC5, B=PC10.
// Display ranges are provisional, NOT quantitative/physical calibrations.
// No model fitting, carbon estimation, or change to EN01 coefficients.

var ROOT = 'projects/japan-landscape/assets/';

var aePCA = ee.Image(ROOT + 'C10_Fujisawa_AE2017_PCA15_LocalFit');
var aeFine = ee.Image(ROOT + 'LIT-P1-03e_Fujisawa_Landscape_5_10_15_10m_v01')
  .select('Fine15');
var s2 = ee.Image(ROOT + 'C10_Fujisawa_S2_2017_L1C_Median10B');

var ndvi = s2.normalizedDifference(['B8', 'B4']).rename('NDVI');

var roi = ee.Geometry.Rectangle([
  139.395683041579, 35.37085418061849,
  139.44237493611024, 35.406400386021225
]);

Map.setOptions('HYBRID');
Map.centerObject(roi, 13);

// 全域のRGB（R=PC2, G=PC5, B=PC10）
Map.addLayer(
  aePCA.select(['PC2','PC5','PC10']),
  {min: [-0.15,-0.15,-0.15], max: [0.15,0.15,0.15]},
  'AE PCA RGB (PC2,PC5,PC10)', true
);

// S2-NDVI
Map.addLayer(
  ndvi,
  {min: 0, max: 0.85, palette:['70452c','e6d98c','83bd65','146b43']},
  'NDVI 2017', false
);

// NDVI 0.4–0.6 に限定
var ndvi46 = ndvi.gte(0.4).and(ndvi.lt(0.6));
Map.addLayer(
  aePCA.select(['PC2','PC5','PC10']).updateMask(ndvi46),
  {min: [-0.15,-0.15,-0.15], max: [0.15,0.15,0.15]},
  'AE PCA RGB within NDVI 0.4-0.6', false
);

// 樹林主体
Map.addLayer(
  aeFine.eq(30).selfMask(),
  {palette:['006400'], opacity:0.5},
  'AE3 樹林主体', false
);

// 斜面樹林
Map.addLayer(
  aeFine.eq(71).selfMask(),
  {palette:['228B22'], opacity:0.5},
  'AE7-1 斜面樹林優勢型', false
);

// 農地混在型樹林
Map.addLayer(
  aeFine.eq(72).selfMask(),
  {palette:['7FBF3F'], opacity:0.5},
  'AE7-2 農地混在型樹林', false
);

// 農住混合
Map.addLayer(
  aeFine.eq(91).selfMask(),
  {palette:['FFA500'], opacity:0.5},
  'AE9-1 農住混合型', false
);

// 住宅集積
Map.addLayer(
  aeFine.eq(92).selfMask(),
  {palette:['FF69B4'], opacity:0.5},
  'AE9-2 住宅集積型', false
);

print('AE PCA bands', aePCA.bandNames());
