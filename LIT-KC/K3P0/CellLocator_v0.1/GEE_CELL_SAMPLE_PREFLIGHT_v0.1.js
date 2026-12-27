// LIT K3-P0 / G2-04 source access & cell-grid preflight v0.1
// READ-ONLY GEE asset inspection. Does NOT fit a model or alter existing images.
// Optional export writes a NEW CSV to user's Drive when EXPORT_CELL_CSV=true.
// Current acceptance: UNEXECUTED. Do not claim GEE availability or PASS from this file.
var ROOT='projects/japan-landscape/assets/';
var AE_ID=ROOT+'LIT-P1-03e_Fujisawa_Landscape_5_10_15_10m_v01';
var PC_ID=ROOT+'C10_Fujisawa_AE2017_PCA15_LocalFit';
var S2_ID=ROOT+'C10_Fujisawa_S2_2017_L1C_Median10B';
var ROI=ee.Geometry.Rectangle([354260,3915280,358570,3919300],'EPSG:32654',false);
var GRID=[10,0,354260,0,-10,3919300];
var P=ee.Projection('EPSG:32654',GRID);
var WIDTH=431, HEIGHT=402;
var CODES=[1,2,11,12,21,22,30,40,50,60,71,72,80,91,92];
var EXPORT_CELL_CSV=false; // Change to true only after manually confirming metadata/counts.
var aeRaw=ee.Image(AE_ID), pcRaw=ee.Image(PC_ID), s2Raw=ee.Image(S2_ID);
print('AE bands/native projection',aeRaw.bandNames(),aeRaw.select('Fine15').projection());
print('PCA bands/native projection',pcRaw.bandNames(),pcRaw.select('PC2').projection());
print('S2 bands/native projection',s2Raw.bandNames(),s2Raw.select('B8').projection());
print('Target projection, ROI area, grid dimensions',P,ROI.area(),WIDTH,HEIGHT);
var ae=aeRaw.select('Fine15');
var pc3=pcRaw.select(['PC2','PC5','PC10']);
var pc15=pcRaw.select(ee.List.sequence(1,15).map(function(n){return ee.String('PC').cat(ee.Number(n).format('%d'));}));
var ndvi=s2Raw.normalizedDifference(['B8','B4']).rename('NDVI');
var known=ae.remap(CODES,CODES.map(function(){return 1;}),0).eq(1);
var mask3=pc3.mask().reduce(ee.Reducer.min()).and(ndvi.mask()).and(ae.mask()).and(known).gt(0).unmask(0).gt(0);
var mask15=pc15.mask().reduce(ee.Reducer.min()).and(ndvi.mask()).and(ae.mask()).and(known).gt(0).unmask(0).gt(0);
var count=ee.Image.constant(1).rename('n');
function n(mask){return count.updateMask(mask).reduceRegion({reducer:ee.Reducer.count(),geometry:ROI,crs:'EPSG:32654',crsTransform:GRID,maxPixels:1e8,tileScale:4}).get('n');}
print('S06 valid3 count (historical CSV 167245): ',n(mask3));
print('S03 all15 count (historical CSV 167210): ',n(mask15));
print('only3 not all15 (expect 35 IF mask hypothesis true): ',n(mask3.and(mask15.not())));
// Pixel coordinate integer values MUST be checked against 0..430 and 0..401 before relying on grid_id.
var xy=ee.Image.pixelCoordinates(P);
var col=xy.select('x').rename('col').toInt32();
var row=xy.select('y').rename('row').toInt32();
var gridid=row.multiply(WIDTH).add(col).rename('grid_id').toInt32();
var xcenter=col.add(0.5).multiply(10).add(354260).rename('x_center_m');
var ycenter=ee.Image.constant(3919300).subtract(row.add(0.5).multiply(10)).rename('y_center_m');
var valid15=mask15.unmask(0).toByte().rename('valid_all_PC1_15');
var sample=ee.Image.cat([gridid,row,col,xcenter,ycenter,ae.rename('Fine15').toInt16(),pc3,ndvi,valid15]).updateMask(mask3);
var qa=sample.select(['row','col','grid_id']).reduceRegion({reducer:ee.Reducer.minMax(),geometry:ROI,crs:'EPSG:32654',crsTransform:GRID,maxPixels:1e8,tileScale:4});
print('row/col/id ranges MUST fit [0,401]/[0,430]/[0,173261]',qa);
// A small test sample only; no aggregate G2-04 source is overwritten.
print('5 cells preview',sample.sample({region:ROI,projection:P,numPixels:5,seed:17,geometries:false,tileScale:4}));
if(EXPORT_CELL_CSV){
  var cells=sample.sample({region:ROI,projection:P,geometries:false,tileScale:8,dropNulls:true});
  Export.table.toDrive({collection:cells,description:'LIT_K3P0_G204_CELL_SAMPLE_2017_v0_1_NEW',fileFormat:'CSV',selectors:['grid_id','row','col','x_center_m','y_center_m','Fine15','PC2','PC5','PC10','NDVI','valid_all_PC1_15']});
}
// Never use this export as science-independent truth: S2 NDVI and AE-PCA are remotely sensed predictors/observations.
// Spatial block CV design follows only after actual cell-wise mask/asset fingerprint checks.
