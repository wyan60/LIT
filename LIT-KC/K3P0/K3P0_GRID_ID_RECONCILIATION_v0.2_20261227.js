// K3-P0 grid ID count reconciliation v0.2, READ ONLY.
// Addresses prior countDistinct=167246 vs count=167245 anomaly.
// Use same image/grid and derive the affine bijection gate independently.
var root='projects/japan-landscape/assets/';
var ae=ee.Image(root+'LIT-P1-03e_Fujisawa_Landscape_5_10_15_10m_v01').select('Fine15');
var pc=ee.Image(root+'C10_Fujisawa_AE2017_PCA15_LocalFit').select(['PC2','PC5','PC10']);
var s2=ee.Image(root+'C10_Fujisawa_S2_2017_L1C_Median10B');
var grid=[10,0,354260,0,-10,3919300];
var proj=ee.Projection('EPSG:32654',grid);
var roi=ee.Geometry.Rectangle([354260,3915280,358570,3919300],'EPSG:32654',false);
var codes=[1,2,11,12,21,22,30,40,50,60,71,72,80,91,92];
var valid=ae.mask().and(ae.remap(codes,codes.map(function(){return 1;}),0).eq(1)))
  .and(pc.mask().reduce(ee.Reducer.min()))
  .and(s2.normalizedDifference(['B8','B4']).mask()).unmask(0).gt(0);
var xy=ee.Image.pixelCoordinates(proj);
var row=xy.select('y').toInt64();
var col=xy.select('x').toInt64();
var id=row.multiply(431).add(col).rename('grid_id').toInt64().updateMask(valid);
var inBounds=row.gte(0).and(row.lte(401)).and(col.gte(0)).and(col.lte(430));
var decodedRow=id.divide(431).floor().toInt64();
var decodedCol=id.mod(431).toInt64();
var encodeError=decodedRow.neq(row).or(decodedCol.neq(col));
var args={geometry:roi,crs:'EPSG:32654',crsTransform:grid,maxPixels:1e8,tileScale:8};
function s01(img){return ee.Number(img.rename('n').updateMask(valid).reduceRegion(
 Object.assign({reducer:ee.Reducer.sum().unweighted()},args)).get('n'));}
var count=ee.Number(ee.Image.constant(1).updateMask(valid).reduceRegion(
 Object.assign({reducer:ee.Reducer.count()},args)).get('constant'));
var outside=s01(inBounds.not().toByte());
var decodeErrors=s01(encodeError.toByte());
print('valid_pixel_count',count);
print('out_of_bounds_count',outside);
print('ID_roundtrip_decode_errors',decodeErrors);
print('countDistinct_original_diagnostic',id.reduceRegion(
 Object.assign({reducer:ee.Reducer.countDistinct()},args)).get('grid_id'));
print('countDistinctNonNull_diagnostic',id.reduceRegion(
 Object.assign({reducer:ee.Reducer.countDistinctNonNull()},args)).get('grid_id'));
print('AFFINE_GRID_BIJECTION_GATE',ee.Algorithms.If(
 count.eq(167245).and(outside.eq(0)).and(decodeErrors.eq(0)),
 'PASS_DETERMINISTIC_GRID_MAPPING','HOLD'));
print('Note: Pixel coordinates supply one ID for each grid pixel. With 0<=col<431, id=row*431+col is injective. Distinct reducer anomaly needs separate algorithm audit.');
// No export; this is not a historical Run receipt or scientific model validation.
