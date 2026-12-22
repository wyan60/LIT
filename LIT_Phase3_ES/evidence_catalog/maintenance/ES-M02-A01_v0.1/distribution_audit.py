import sys,json,pathlib
import numpy as np
from osgeo import gdal
p=pathlib.Path(sys.argv[1]);dest=pathlib.Path(sys.argv[2]);ds=gdal.Open(str(p));raw,dist,cd,fid,st=ds.ReadAsArray();valid=st!=-9999; assigned=st==1
assert np.all(raw[~assigned]==-9999) and np.all(fid[~assigned]==-9999) and np.all(raw[assigned]>0)
v=raw[assigned];quant={str(i):float(x) for i,x in zip([0,1,5,25,50,75,95,99,100],np.percentile(v,[0,1,5,25,50,75,95,99,100]))}
# Sensitivity at round reporting distances, not an adoption criterion.
thresholds=[10,20,30,50,100,200];counts=[int((assigned&(dist<=i)).sum()) for i in thresholds]
private={'raw_values_unverified_unit_quantiles':quant,'raw_distinct':int(len(np.unique(v))), 'raw_mean':float(v.mean()),'raw_std':float(v.std()),'n':int(len(v)),'status':'diagnostic only'}
public={'boundary_mask_no_raw_leak':True,'fid_no_leak':True,'positive_raw_count':len(v),'valid_count':int(valid.sum()),'distance_reporting_bins_m':thresholds,'diagnostic_counts_at_bins':counts,'notes':'Exploratory summaries, not acceptance thresholds; 2015 boundary not modern.'}
json.dump(private,open(dest/'raw_distribution_PRIVATE.json','w'),indent=2);print(json.dumps(public,indent=2))
