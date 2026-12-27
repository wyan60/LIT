// LIT K3-04 population-only preflight v0.1, 2026-12-27
// READ ONLY; no Export, no model fit, no source image updates.
var root='projects/japan-landscape/assets/';
var ae=ee.Image(root+'LIT-P1-03e_Fujisawa_Landscape_5_10_15_10m_v01').select('Fine15');
var pc=ee.Image(root+'C10_Fujisawa_AE2017_PCA15_LocalFit').select(['PC2','PC5','PC10']);
var s2=ee.Image(root+'C10_Fujisawa_S2_2017_L1C_Median10B');
var roi=ee.Geometry.Rectangle([354260,3915280,358570,3919300],'EPSG:32654',false);
var grid=[10,0,354260,0,-10,3919300];
var codes=[1,2,11,12,21,22,30,40,50,60,71,72,80,91,92];
var ndvi=s2.normalizedDifference(['B8','B4']).rename('NDVI');
var known=ae.remap(codes,codes.map(function(){return 1;}),0).eq(1);
var valid=ae.mask().and(known).and(ndvi.mask())
  .and(pc.mask().reduce(ee.Reducer.min())).unmask(0).gt(0);
var y=ndvi.toDouble().updateMask(valid);
var p2=pc.select('PC2').toDouble().updateMask(valid);
var p5=pc.select('PC5').toDouble().updateMask(valid);
var p10=pc.select('PC10').toDouble().updateMask(valid);
var one=ee.Image.constant(1).rename('n').toDouble().updateMask(valid);
var moments=ee.Image.cat([
 one,y.rename('sum_NDVI'),y.multiply(y).rename('sq_NDVI'),
 p2.rename('sum_PC2'),p2.multiply(p2).rename('sq_PC2'),
 p5.rename('sum_PC5'),p5.multiply(p5).rename('sq_PC5'),
 p10.rename('sum_PC10'),p10.multiply(p10).rename('sq_PC10'),
 ae.rename('class_code').toInt32()
]).updateMask(valid);
var result=moments.reduceRegion({
 reducer:ee.Reducer.sum().unweighted().repeat(9).group({groupField:9,groupName:'Fine15'}),
 geometry:roi,crs:'EPSG:32654',crsTransform:grid,
 maxPixels:1e8,tileScale:4
});
var groups=ee.List(result.get('groups'));
var table=ee.FeatureCollection(groups.map(function(g){
 g=ee.Dictionary(g);var a=ee.List(g.get('sum'));var n=ee.Number(a.get(0));
 var o={Fine15:g.get('Fine15'),valid_cells:n};
 [['NDVI',1],['PC2',3],['PC5',5],['PC10',7]].forEach(function(v){
  var m=ee.Number(a.get(v[1])).divide(n);
  var variance=ee.Number(a.get(v[1]+1)).divide(n).subtract(m.multiply(m)).max(0);
  o[v[0]+'_mean']=m;o[v[0]+'_sd']=variance.sqrt();
 });
 return ee.Feature(null,o);
})).sort('Fine15');
print('K3-04 15-class population counts and moments',table);
print('K3-04 population class count',table.size());
print('K3-04 population valid pixels EXPECT 167245',table.aggregate_sum('valid_cells'));
