// LIT-VALID G2-04 S06 v0.1 | 2017 AE Fine15: NDVI ~ PC2+PC5+PC10
// Candidate M2a explanatory model, NOT a biomass/carbon-density model.
// 15 AE classes retained, GH agricultural facility (ES code160) excluded;
// GH soil-carbon accounting stays unchanged. Do not overwrite existing EN01.
// One grouped, unweighted reduction of sufficient statistics for all 15 classes.
// Coefficients and in-sample R2/RMSE are descriptive; spatial holdout pending.
// No source Asset writes. CSV export intended (GEE Tasks).

var ROOT='projects/japan-landscape/assets/';
var AE_ID=ROOT+'LIT-P1-03e_Fujisawa_Landscape_5_10_15_10m_v01';
var PC_ID=ROOT+'C10_Fujisawa_AE2017_PCA15_LocalFit';
var S2_ID=ROOT+'C10_Fujisawa_S2_2017_L1C_Median10B';
var ROI=ee.Geometry.Rectangle([354260,3915280,358570,3919300],
                               'EPSG:32654',false);
var GRID=[10,0,354260,0,-10,3919300];
var EXPORT_CSV=true;
var MIN_N=100;
var CODES=[1,2,11,12,21,22,30,40,50,60,71,72,80,91,92];
var LABELS=['谷戸集落・農地混在型','起伏地住宅混在型',
  '施設・道路混在型','大型施設','畑作集積型','施設・道路混在型畑作',
  '樹林主体','低地水田系','植生混在型畑作','施設・住宅混合',
  '斜面樹林優勢型','農地混在型樹林','畑主体・建物混在型',
  '農住混合型','住宅集積型'];
var labelDict=ee.Dictionary.fromLists(
  ee.List(CODES).map(function(c){return ee.Number(c).format('%d');}),
  ee.List(LABELS));
var ae=ee.Image(AE_ID).select('Fine15');
var pcs=ee.Image(PC_ID).select(['PC2','PC5','PC10']);
var s2=ee.Image(S2_ID);
var y=s2.normalizedDifference(['B8','B4']).rename('NDVI');
var valid=pcs.mask().reduce(ee.Reducer.min())
  .and(y.mask()).and(ae.mask()).and(
    ae.remap(CODES,CODES.map(function(){return 1;}),0).eq(1)
  ).gt(0).unmask(0).gt(0);
var a=pcs.select('PC2').toDouble().updateMask(valid);
var b=pcs.select('PC5').toDouble().updateMask(valid);
var c=pcs.select('PC10').toDouble().updateMask(valid);
var t=y.toDouble().updateMask(valid);
var one=ee.Image.constant(1).toDouble().updateMask(valid);
var terms=ee.Image.cat([
  one.rename('n'),
  a.rename('sa'),b.rename('sb'),c.rename('sc'),t.rename('sy'),
  a.multiply(a).rename('saa'),b.multiply(b).rename('sbb'),
  c.multiply(c).rename('scc'),
  a.multiply(b).rename('sab'),a.multiply(c).rename('sac'),
  b.multiply(c).rename('sbc'),
  a.multiply(t).rename('say'),b.multiply(t).rename('sby'),
  c.multiply(t).rename('scy'),t.multiply(t).rename('syy')
]).addBands(ae.rename('class_code').toInt32()).updateMask(valid);
var aggregated=terms.reduceRegion({
  reducer:ee.Reducer.sum().unweighted().repeat(15)
    .group({groupField:15,groupName:'class_code'}),
  geometry:ROI,crs:'EPSG:32654',crsTransform:GRID,
  maxPixels:1e8,tileScale:4
});
var groupList=ee.List(ee.Dictionary(aggregated).get('groups',ee.List([])));

// Each class: centered normal equations Sxx * slopes = Sxy.
// A tiny diagonal stabilizer (relative to mean diagonal), disclosed as
// numerical regularization, not an inferential or biological assumption.
var table=ee.FeatureCollection(groupList.map(function(record){
  var row=ee.Dictionary(record);
  var code=ee.Number(row.get('class_code'));
  var s=ee.List(row.get('sum'));
  function z(i){return ee.Number(s.get(i));}
  var n=z(0), sa=z(1),sb=z(2),sc=z(3),sy=z(4);
  var va=z(5).subtract(sa.multiply(sa).divide(n));
  var vb=z(6).subtract(sb.multiply(sb).divide(n));
  var vc=z(7).subtract(sc.multiply(sc).divide(n));
  var ab=z(8).subtract(sa.multiply(sb).divide(n));
  var ac=z(9).subtract(sa.multiply(sc).divide(n));
  var bc=z(10).subtract(sb.multiply(sc).divide(n));
  var ay=z(11).subtract(sa.multiply(sy).divide(n));
  var by=z(12).subtract(sb.multiply(sy).divide(n));
  var cy=z(13).subtract(sc.multiply(sy).divide(n));
  var yy=z(14).subtract(sy.multiply(sy).divide(n));
  var trace=va.add(vb).add(vc);
  var eps=trace.divide(3).multiply(1e-10).max(1e-15);
  var mat=ee.Array([
    [va.add(eps),ab,ac],[ab,vb.add(eps),bc],[ac,bc,vc.add(eps)]
  ]);
  var rhs=ee.Array([[ay],[by],[cy]]);
  var slopes=mat.matrixSolve(rhs);
  var beta2=ee.Number(slopes.get([0,0]));
  var beta5=ee.Number(slopes.get([1,0]));
  var beta10=ee.Number(slopes.get([2,0]));
  var intercept=sy.subtract(beta2.multiply(sa))
    .subtract(beta5.multiply(sb)).subtract(beta10.multiply(sc))
    .divide(n);
  var explained=beta2.multiply(ay).add(beta5.multiply(by))
    .add(beta10.multiply(cy));
  var sse=yy.subtract(explained).max(0);
  var r2=ee.Algorithms.If(yy.gt(1e-12),
    ee.Number(1).subtract(sse.divide(yy)),null);
  var ok=n.gte(MIN_N).and(yy.gt(1e-12))
    .and(va.gt(1e-12)).and(vb.gt(1e-12)).and(vc.gt(1e-12));
  return ee.Feature(null,{
    fine15_code:code,ae_label:labelDict.get(code.format('%d')),
    valid_cells:n,valid_area_ha:n.multiply(.01),
    ndvi_mean:sy.divide(n),
    beta_intercept:ee.Algorithms.If(ok,intercept,null),
    beta_PC2:ee.Algorithms.If(ok,beta2,null),
    beta_PC5:ee.Algorithms.If(ok,beta5,null),
    beta_PC10:ee.Algorithms.If(ok,beta10,null),
    in_sample_R2:ee.Algorithms.If(ok,r2,null),
    in_sample_RMSE:ee.Algorithms.If(ok,sse.divide(n).sqrt(),null),
    status:ee.Algorithms.If(ok,'DIAGNOSTIC_OLS','HOLD_LOW_N_OR_ZERO_VARIANCE'),
    numeric_ridge_eps:eps,
    source_year:2017,
    model:'NDVI=intercept+beta_PC2*PC2+beta_PC5*PC5+beta_PC10*PC10',
    interpretation:'NDVI explanation only; NOT biomass/carbon estimation'
  });
})).sort('fine15_code');

print('G2-04 S06 | expected 15 Fine15 rows',table);
print('Number of classes',table.size());
print('Total common valid cells',table.aggregate_sum('valid_cells'));
print('Diagnostic forest vs mixed classes',
  table.filter(ee.Filter.inList('fine15_code',[30,71,72,91,92])));
Map.setOptions('HYBRID');
Map.centerObject(ROI,13);
Map.addLayer(y,{min:0,max:0.85,
  palette:['70452c','e6d98c','83bd65','146b43']},
  'Observed S2 NDVI 2017',true);
Map.addLayer(ae.eq(91).selfMask(),{palette:['f5a623'],opacity:0.35},
  'AE9-1 mixed settlement',false);
if(EXPORT_CSV){
  Export.table.toDrive({
    collection:table,
    description:'LIT-VALID-G2-04_S06_AE15_PC2510_NDVI_OLS_2017_v0_1',
    fileFormat:'CSV'
  });
}
// Acceptance: 15 unique classes, integer N, fit status, finite coefficients,
// plausible R2, and comparison with future spatially blocked holdout.
// M2a does not supersede observed NDVI. 2015 H27 land-use is not used to train.
// The facility agriculture code160 is handled separately as soil carbon only.
