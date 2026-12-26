// LIT-VALID-G2-04-S03 v0.1 (2026-12-26)
// NDVI-stratified AE PC1-15 descriptions for the SAME 2017 Fujisawa pixels.
// Scientific question: at similar NDVI, do AE landscape types retain different
// PCA feature distributions? This is descriptive, not a vegetation-type classifier.
// Earth Engine: one grouped, UNWEIGHTED reduceRegion to avoid concurrency errors.
// Read-only assets. Export to Google Drive is opt-in. No coefficient changes.
// Prior S02 noninteger pixel-count issue motivates unweighted center-pixel sums.

var ROOT = 'projects/japan-landscape/assets/';
var CLASS_ID = ROOT + 'LIT-P1-03e_Fujisawa_Landscape_5_10_15_10m_v01';
var PC_ID = ROOT + 'C10_Fujisawa_AE2017_PCA15_LocalFit';
var S2_ID = ROOT + 'C10_Fujisawa_S2_2017_L1C_Median10B';
var ROI = ee.Geometry.Rectangle([
  139.395683041579, 35.37085418061849,
  139.44237493611024, 35.406400386021225
]);
var CRS = 'EPSG:32654';
var GRID = [10, 0, 354260, 0, -10, 3919300];
var EXPORT_CSV = false;
var MIN_N = 30; // small groups flagged rather than silently dropped

var codeList = [1,2,11,12,21,22,30,40,50,60,71,72,80,91,92];
var nameList = [
  '谷戸集落・農地混在型','起伏地住宅混在型',
  '施設・道路混在型','大型施設',
  '畑作集積型','施設・道路混在型畑作',
  '樹林主体','低地水田系','植生混在型畑作',
  '施設・住宅混合','斜面樹林優勢型','農地混在型樹林',
  '畑主体・建物混在型','農住混合型','住宅集積型'
];
var pcNames = [];
for (var i=1;i<=15;i++) pcNames.push('PC'+i);

var lc = ee.Image(CLASS_ID).select('Fine15');
var pc = ee.Image(PC_ID).select(pcNames);
var s2 = ee.Image(S2_ID);
var ndvi = s2.normalizedDifference(['B8','B4']).rename('NDVI');

// Six NDVI bins. NDVI<0 gets bin=0; otherwise bins [0,.2), ...,[.8,1].
// Their different relative frequencies are NOT evidence of tree-cover area.
var ndviBin = ndvi.multiply(5).floor().clamp(-1,4).add(1)
  .toInt16().rename('ndvi_bin');
var binLabels = ['[-1,0)','[0,0.2)','[0.2,0.4)',
  '[0.4,0.6)','[0.6,0.8)','[0.8,1]'];

// All PC bands, NDVI and class must be valid. Enforce binary equal weighting.
var combined = pc.mask().reduce(ee.Reducer.min())
  .and(ndvi.mask()).and(lc.mask()).gt(0).unmask(0);
var x = pc.unmask(0).updateMask(combined).toDouble();
var y = ndvi.unmask(0).updateMask(combined).toDouble();
var squares = x.multiply(x).rename(pcNames.map(function(n){return n+'_sq';}));
var count = ee.Image.constant(1).rename('n').updateMask(combined).toDouble();
// Group numeric ID: fine15_code*10+bin. Exact distinct code and bin recovery.
var group = lc.multiply(10).add(ndviBin).rename('class_bin')
  .unmask(0).updateMask(combined).toInt16();
// Moments order: PC1-15 sums, PC1-15 squared sums, NDVI sum, N = 32;
// group band index = 32 (zero-based).
var momentBandCount = 32;
var moments = x.addBands(squares).addBands(y).addBands(count)
  .addBands(group).updateMask(combined);
print('Moment bands; expected 33', moments.bandNames());

var raw = moments.reduceRegion({
  reducer: ee.Reducer.sum().unweighted().repeat(momentBandCount).group({
    groupField: momentBandCount, groupName: 'class_bin'
  }),
  geometry: ROI, crs: CRS, crsTransform: GRID,
  maxPixels: 1e8, tileScale: 4
});
var groups = ee.List(raw.get('groups'));

var results = ee.FeatureCollection(groups.map(function(rec) {
  var item = ee.Dictionary(rec);
  var groupKey = ee.Number(item.get('class_bin')).toInt();
  var code = groupKey.divide(10).floor().toInt();
  var bin = groupKey.mod(10).toInt();
  var sums = ee.List(item.get('sum'));
  var n = ee.Number(sums.get(31));
  var row = ee.Feature(null, {
    fine15_code:code, ndvi_bin:bin,
    ndvi_bin_label:ee.List(binLabels).get(bin),
    valid_pixels:n,
    valid_area_ha:n.multiply(0.01),
    ndvi_mean:ee.Number(sums.get(30)).divide(n),
    interpretation_ready:n.gte(MIN_N),
    source_year:2017,
    method:'single_grouped_unweighted_moments'
  });
  var label = ee.Dictionary.fromLists(
    ee.List(codeList).map(function(v){return ee.Number(v).format('%d');}),
    ee.List(nameList)
  );
  row = row.set('ae_class_name',label.get(code.format('%d')));
  // Preserve raw PCA units; same stored PCA basis in all landscape groups.
  for (var j=0;j<15;j++) {
    var pcMean = ee.Number(sums.get(j)).divide(n);
    var pcVar = ee.Number(sums.get(j+15)).divide(n)
      .subtract(pcMean.multiply(pcMean)).max(0);
    row = row.set(pcNames[j]+'_mean',pcMean)
      .set(pcNames[j]+'_sd',pcVar.sqrt());
  }
  return row;
}));
print('LIT-VALID G2-04 S03 / group × NDVI bin (max 90 rows)',results);
print('Number of populated groups',results.size());
print('Integer valid pixel sum',results.aggregate_sum('valid_pixels'));
print('AE9-1 NDVI strata',results.filter(ee.Filter.eq('fine15_code',91)));
print('Forest reference AE3 NDVI strata',results.filter(ee.Filter.eq('fine15_code',30)));

Map.setOptions('HYBRID');
Map.centerObject(ROI,13);
Map.addLayer(ndvi,{min:0,max:0.85,
  palette:['70452c','e6d98c','83bd65','146b43']},
  '01 S2 NDVI 2017',true);
Map.addLayer(pc.select('PC5'),{min:-0.18,max:0.18,
  palette:['35589a','f8f8f8','b54d3b']},
  '02 AE PC5 (provisional display only)',false);
Map.addLayer(lc.eq(91).selfMask(),{palette:['f5a623'],opacity:0.35},
  '03 AE9-1 farmland-residential mixed',false);

if (EXPORT_CSV) {
  Export.table.toDrive({
    collection:results,
    description:'LIT-VALID-G2-04_Matched_NDVI_AE_PC_2017_v0_1',
    fileFormat:'CSV'
  });
}
// Gate: Do not label PC5 as trees or infer a carbon stock.
// Interpret NDVI bins using forest, field and settlement reference classes.
// Forest classification mask and ES EN01/EN02 remain unchanged.
