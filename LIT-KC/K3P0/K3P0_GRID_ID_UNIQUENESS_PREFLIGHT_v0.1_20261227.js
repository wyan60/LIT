// LIT K3-P0 / Grid cell-ID whole-mask uniqueness gate v0.1 (2026-12-27)
// READ-ONLY. No Export, no model, no changes to any Earth Engine assets.
// Source: K3P0_H27_SEMANTIC_GRID_PREFLIGHT_v0.2_20261227.js
var root='projects/japan-landscape/assets/';
var ae=ee.Image(root+'LIT-P1-03e_Fujisawa_Landscape_5_10_15_10m_v01').select('Fine15');
var pc=ee.Image(root+'C10_Fujisawa_AE2017_PCA15_LocalFit').select(['PC2','PC5','PC10']);
var s2=ee.Image(root+'C10_Fujisawa_S2_2017_L1C_Median10B');
var roi=ee.Geometry.Rectangle([354260,3915280,358570,3919300],'EPSG:32654',false);
var grid=[10,0,354260,0,-10,3919300];
var p=ee.Projection('EPSG:32654',grid);
var codes=[1,2,11,12,21,22,30,40,50,60,71,72,80,91,92];
var known=ae.remap(codes,codes.map(function(){return 1;}),0).eq(1);
var ndvi=s2.normalizedDifference(['B8','B4']);
var valid=ae.mask().and(known).and(pc.mask().reduce(ee.Reducer.min()))
    .and(ndvi.mask()).unmask(0).gt(0);
var xy=ee.Image.pixelCoordinates(p);
var col=xy.select('x').toInt64().rename('col');
var row=xy.select('y').toInt64().rename('row');
var id=row.multiply(431).add(col).rename('grid_id').toInt64();
var inBounds=row.gte(0).and(row.lt(402)).and(col.gte(0)).and(col.lt(431));
var maskedId=id.updateMask(valid);
var maskedOne=ee.Image.constant(1).rename('one').updateMask(valid);
var args={geometry:roi,crs:'EPSG:32654',crsTransform:grid,maxPixels:1e8,tileScale:8};
var nAll=maskedOne.reduceRegion(Object.assign({reducer:ee.Reducer.count()},args)).get('one');
var unique=maskedId.reduceRegion(Object.assign({reducer:ee.Reducer.countDistinct()},args)).get('grid_id');
var nOut=maskedOne.multiply(inBounds.not()).rename('bad').reduceRegion(
    Object.assign({reducer:ee.Reducer.sum().unweighted()},args)).get('bad');
var minmax=ee.Image.cat([row,col,id]).updateMask(valid).reduceRegion(
    Object.assign({reducer:ee.Reducer.minMax()},args));
print('valid_pixel_count_EXPECT_167245',nAll);
print('distinct_grid_id_count_EXPECT_167245',unique);
print('duplicate_id_count_EXPECT_0',ee.Number(nAll).subtract(ee.Number(unique)));
print('out_of_bounds_count_EXPECT_0',nOut);
print('row_col_id_minmax',minmax);
print('ID_uniqueness_gate',ee.Algorithms.If(
 ee.Number(nAll).eq(167245).and(ee.Number(unique).eq(nAll))
 .and(ee.Number(nOut).eq(0)),'PASS','HOLD_OR_FAIL'));
// Direct center-coordinate equality within pixels: deterministic affine-grid centers.
// XY coordinates derived from row/col on the same pixel grid; no exported points.
var xc=col.add(0.5).multiply(10).add(354260);
var yc=ee.Image.constant(3919300).subtract(row.add(0.5).multiply(10));
print('top-left center expected (354265,3919295)',354265,3919295);
print('bottom-right center expected (358565,3915285)',358565,3915285);
print('example_cell_centers',ee.Image.cat([
 id,xc.rename('x_center_m'),yc.rename('y_center_m')
]).updateMask(valid).sample({
 region:roi,projection:p,numPixels:5,seed:27,geometries:false
}));
// The integer ID is unique under verified row/col bounds and 431-column encoding.
// countDistinct is a direct whole-mask QA, not a historical S03/S04 run receipt.
