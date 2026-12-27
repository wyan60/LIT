// LIT K3-P0 v0.2 | H27 semantic mask and grid QA
// READ-ONLY. No export, no model fitting, no source modification.
// Prepared from original G2-04 S04/S03/S06 scripts. LIVE_EXECUTION_NOT_STARTED.
var root = 'projects/japan-landscape/assets/';
var ae = ee.Image(root+'LIT-P1-03e_Fujisawa_Landscape_5_10_15_10m_v01').select('Fine15');
var pc = ee.Image(root+'C10_Fujisawa_AE2017_PCA15_LocalFit');
var s2 = ee.Image(root+'C10_Fujisawa_S2_2017_L1C_Median10B');
var rawLU = ee.Image(root+'C11_H27_LandUse_Reference10m').select(0);
var grid = [10,0,354260,0,-10,3919300];
var proj = ee.Projection('EPSG:32654', grid);
var roiS06 = ee.Geometry.Rectangle([354260,3915280,358570,3919300],'EPSG:32654',false);
var roiS03 = ee.Geometry.Rectangle([139.395683041579,35.37085418061849,139.44237493611024,35.406400386021225]);
var codes = [1,2,11,12,21,22,30,40,50,60,71,72,80,91,92];
var ndvi = s2.normalizedDifference(['B8','B4']);
var allowed = ae.remap(codes,codes.map(function(){return 1;}),0).eq(1);
var m3 = ae.mask().and(allowed).and(ndvi.mask())
  .and(pc.select(['PC2','PC5','PC10']).mask().reduce(ee.Reducer.min()))
  .unmask(0).gt(0);
var m15 = ae.mask().and(allowed).and(ndvi.mask())
  .and(pc.select(ee.List.sequence(1,15).map(function(k){
    return ee.String('PC').cat(ee.Number(k).format('%d'));
  })).mask().reduce(ee.Reducer.min())).unmask(0).gt(0);
// Source S04 explicitly rejects 0, 65535, -9999 from H27 values.
var luValid = rawLU.mask().and(rawLU.gt(0)).and(rawLU.neq(65535))
  .and(rawLU.neq(-9999)).unmask(0).gt(0);
var luMaskOnly = rawLU.mask().unmask(0).gt(0);
var s04valid = ae.mask().and(allowed).and(luValid).and(ndvi.mask())
  .and(ndvi.gte(-1)).and(ndvi.lte(1)).unmask(0).gt(0);
function count(mask,region){
  return ee.Image.constant(1).rename('n').updateMask(mask)
    .reduceRegion({reducer:ee.Reducer.sum().unweighted(),geometry:region,
       crs:'EPSG:32654',crsTransform:grid,maxPixels:1e8,tileScale:4}).get('n');
}
print('Input bands: AE, PC, S2, H27',ae.bandNames(),pc.bandNames(),s2.bandNames(),rawLU.bandNames());
print('Native projections',ae.projection(),pc.select('PC2').projection(),
  s2.select('B8').projection(),rawLU.projection());
print('S03 original ROI M15 (historical 167210)',count(m15,roiS03));
print('S06 original ROI M3 (historical 167245)',count(m3,roiS06));
print('M3/M15 on S06',count(m3,roiS06),count(m15,roiS06));
print('H27 mask-only valid on S06 (historical 167114)',count(luMaskOnly,roiS06));
print('H27 semantic valid (exclude 0,65535,-9999)',count(luValid,roiS06));
print('H27 masked but invalid coded',count(luMaskOnly.and(luValid.not()),roiS06));
print('S04 exact valid on S06 ROI (historical 167114)',count(s04valid,roiS06));
print('M3 intersect H27 semantic',count(m3.and(luValid),roiS06));
print('M3 excluded by H27 semantic',count(m3.and(luValid.not()),roiS06));
print('S04 valid but not M3',count(s04valid.and(m3.not()),roiS06));
// 10 m grid and pixel coordinates. No full-cell export.
var xy = ee.Image.pixelCoordinates(proj);
var col = xy.select('x').rename('col').toInt32();
var row = xy.select('y').rename('row').toInt32();
var id = row.multiply(431).add(col).rename('grid_id').toInt32();
var image = ee.Image.cat([row,col,id]).updateMask(m3);
print('Grid row/col/grid_id extrema',image.reduceRegion({
  reducer:ee.Reducer.minMax(),geometry:roiS06,crs:'EPSG:32654',
  crsTransform:grid,maxPixels:1e8,tileScale:4
}));
print('Grid 5-cell coordinates for manual uniqueness QA',image.sample({
  region:roiS06,projection:proj,numPixels:5,seed:19,geometries:true
}));
// NOTE: min/max and a five-cell sample do not prove full-cell ID uniqueness.
// Need a separately justified full-coverage uniqueness method to mark FULL_UNIQUENESS_PASS.
