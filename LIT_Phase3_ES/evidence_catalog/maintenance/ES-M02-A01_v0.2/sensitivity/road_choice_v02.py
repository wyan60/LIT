#!/usr/bin/env python3
"""Exact distinct-road and distinct-raw-value alternative diagnostic; no formal acceptance.
Use the baseline grid. At a hypothetical query location displacement e, difference
of distances to any two fixed lines changes by at most 2e (triangle inequality).
This is not a bound on actual datum/registration errors; no threshold adopted.
"""
import csv,hashlib,json,math,pathlib,sys
from collections import defaultdict,Counter
import numpy as np
from osgeo import gdal,ogr
from pyproj.transformer import TransformerGroup,AreaOfInterest
from scipy.spatial import cKDTree
from scipy import ndimage
gdal.UseExceptions();ogr.UseExceptions()
C=json.load(open(sys.argv[1]));P=pathlib.Path(sys.argv[2]);V=pathlib.Path(sys.argv[3]);P.mkdir(exist_ok=True,parents=True);V.mkdir(exist_ok=True,parents=True)
def digest(p):return hashlib.sha256(pathlib.Path(p).read_bytes()).hexdigest()
manifest={k:{"name":pathlib.Path(C[k]).name,"bytes":pathlib.Path(C[k]).stat().st_size,"sha256":digest(C[k])} for k in ["source","baseline","landscape","z03"]}
assert manifest["source"]["sha256"]==C["source_sha256"]
ds=gdal.Open(C["baseline"]);ls=gdal.Open(C["landscape"]);zs=gdal.Open(C["z03"])
g=ds.GetGeoTransform();shape=(ds.RasterYSize,ds.RasterXSize)
assert g==ls.GetGeoTransform()==zs.GetGeoTransform() and all(ds.GetSpatialRef().IsSame(x.GetSpatialRef()) for x in (ls,zs))
raw,base_dist,_,base_fid,status=ds.ReadAsArray();fine=ls.GetRasterBand(3).ReadAsArray();z03=zs.ReadAsArray()
valid=status!=-9999;ok=status==1;r,c=np.nonzero(ok);Q=np.c_[g[0]+(c+.5)*g[1],g[3]+(r+.5)*g[5]];bf=base_fid[ok].astype('int64')
assert np.all(raw[ok]>0) and np.all(bf>=0)
src=ogr.Open('/vsizip/'+str(pathlib.Path(C["source"]).resolve())+'/ROSN_LIN.SHP');layer=src.GetLayer()
t=TransformerGroup(C["crs_source"],C["crs_grid"],always_xy=True,area_of_interest=AreaOfInterest(139.35,35.25,139.55,35.5)).transformers[0]
aa=[];bb=[];ff=[];groups={};prices={};by_group=defaultdict(set)
def parts(geom):
 if geom.GetGeometryName()=='LINESTRING':yield np.array(geom.GetPoints())[:,:2]
 else:
  for i in range(geom.GetGeometryCount()):yield from parts(geom.GetGeometryRef(i))
for f in layer:
 fid=f.GetFID();group=str(f['ROSEN_N']).strip();price=float(f['ROSEN_K'])
 assert group and price>0
 groups[fid]=group;prices[fid]=price;by_group[group].add(price)
 for p in parts(f.GetGeometryRef()):
  x,y=t.transform(p[:,0],p[:,1]);xy=np.c_[x,y]
  for a,b in zip(xy[:-1],xy[1:]):
   n=max(1,math.ceil(np.linalg.norm(b-a)/C["search_subsegment_max_m"]));v=np.linspace(a,b,n+1);aa.extend(v[:-1]);bb.extend(v[1:]);ff.extend([fid]*n)
assert all(len(x)==1 for x in by_group.values())
ids=sorted(groups);gmap={x:i for i,x in enumerate(sorted(by_group))};fidg=np.full(max(ids)+1,-1,dtype=int);fidp=np.full(max(ids)+1,np.nan)
for fid in ids:fidg[fid]=gmap[groups[fid]];fidp[fid]=prices[fid]
assert np.array_equal(fidp[bf],raw[ok])
A=np.array(aa);B=np.array(bb);F=np.array(ff);G=fidg[F];R=fidp[F];M=(A+B)/2
T=cKDTree(M);H=float(np.max(np.linalg.norm(B-A,axis=1))/2)
def dist(q,ii):
 v=B[ii]-A[ii];w=q-A[ii];d=np.sum(v*v,axis=-1);s=np.divide(np.sum(v*w,axis=-1),d,out=np.zeros_like(d),where=d>0)
 return np.linalg.norm(w-np.clip(s,0,1)[...,None]*v,axis=-1)
group_d=np.empty(len(Q));value_d=np.empty(len(Q));alt_value=np.empty(len(Q));alt_group_id=np.empty(len(Q),int);nearest_d=np.empty(len(Q));expanded=0
for start in range(0,len(Q),2000):
 stop=min(start+2000,len(Q));batch=Q[start:stop];_,jj=T.query(batch,k=C["neighbor_initial_k"])
 for j,(q,ii) in enumerate(zip(batch,jj)):
  n=start+j;group=fidg[bf[n]];value=fidp[bf[n]];k=C["neighbor_initial_k"]
  # Find any subsegment with different raw price to bound search. A different price necessarily has a different group.
  while not np.any(R[ii]!=value):
   k=min(k*2,len(A));_,ii=T.query(q,k=k);expanded+=1
   if k==len(A) and not np.any(R[ii]!=value):raise RuntimeError("No distinct value in entire source")
  ub=dist(q,ii[R[ii]!=value]).min()
  near=np.array(T.query_ball_point(q,ub+H+1e-7));dd=dist(q,near);nearest_d[n]=dd.min()
  ag=near[G[near]!=group];ad=dd[G[near]!=group];ap=near[R[near]!=value];pd=dd[R[near]!=value]
  ai=ag[np.argmin(ad)];pi=ap[np.argmin(pd)]
  group_d[n]=ad.min();value_d[n]=pd.min();alt_group_id[n]=G[ai];alt_value[n]=R[pi]
 print(f"processed {stop}/{len(Q)}",flush=True)
base=base_dist[ok];maxerr=float(np.max(np.abs(nearest_d-base)))
assert maxerr<1e-6
gm=np.maximum(0,group_d-base);vm=np.maximum(0,value_d-base);assert np.all(vm+1e-7>=gm)
# independent brute-force validation, deterministically selected across grid
checks=[]
for i in np.linspace(0,len(Q)-1,80,dtype=int):
 d=dist(Q[i],np.arange(len(A)));b0=d.min();b1=d[G!=fidg[bf[i]]].min();b2=d[R!=fidp[bf[i]]].min()
 checks.append([abs(b0-nearest_d[i]),abs(b1-group_d[i]),abs(b2-value_d[i])])
errs=np.max(checks,axis=0);assert np.max(errs)<1e-6
def stat(a):
 return {k:round(float(x),4) for k,x in zip(["min","p10","p25","p50","p75","p90","p95","max"],np.percentile(a,[0,10,25,50,75,90,95,100]))}
rows=[]
for threshold in C["distance_scenarios_m"]:
 for e in C["hypothetical_shift_m"]:
  proximity=base<=threshold
  prox_guard=base+e<=threshold
  # Strict gap: no claim if tie, includes uncertainty from querying within model.
  pg=gm>2*e+1e-7;pv=vm>2*e+1e-7
  rows.append({"scenario_distance_m":threshold,"hypothetical_query_shift_m":e,"inside_cells":len(Q),"nominal_proximity_cells":int(proximity.sum()),"distance_guard_cells":int(prox_guard.sum()),"distance_and_group_margin_cells":int((prox_guard&pg).sum()),"distance_and_value_margin_cells":int((prox_guard&pv).sum())})
def write_csv(path,rows):
 with open(path,"w",newline="") as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
write_csv(P/"scenario_counts.csv",rows)
# Parallel group coverage: retain per-zone & class raw statistics only privately.
group_rows=[]
for typ,a in [('Z03',z03),('Fine15',fine)]:
 for key in np.unique(a[valid]):
  label=a[ok]==key;n=int(label.sum());total=int((valid&(a==key)).sum())
  for threshold in C["distance_scenarios_m"]:
   cut=label&(base<=threshold)
   for e in [0,9]:
    m=label&(base+e<=threshold)&(vm>2*e+1e-7)
    group_rows.append({"axis":typ,"id":int(key),"valid_cells":total,"inside_cells":n,"scenario_distance_m":threshold,"hypothetical_shift_m":e,"nominal_cells":int(cut.sum()),"guarded_value_cells":int(m.sum()),"raw_nominal_mean":float(raw[ok][cut].mean()) if cut.any() else None,"raw_guarded_mean":float(raw[ok][m].mean()) if m.any() else None})
write_csv(V/"parallel_scenarios_private.csv",group_rows)
# Actual Fine15 connected components, not final 16; coverage stats under scenario range, both adjacency rules.
component_rows=[];parallel={}
for conn in [4,8]:
 labs=np.zeros(shape,dtype=np.int32);offset=0
 for code in np.unique(fine[valid]):
  label,num=ndimage.label(valid&(fine==code),structure=ndimage.generate_binary_structure(2,1 if conn==4 else 2));labs[label>0]=label[label>0]+offset;offset+=num
 labinside=labs[ok];total=np.bincount(labs[valid],minlength=offset+1);inside=np.bincount(labinside,minlength=offset+1)
 rowcounts=[]
 for threshold in C["distance_scenarios_m"]:
  for e in [0,9]:
   good=(base+e<=threshold)&(vm>2*e+1e-7); counts=np.bincount(labinside[good],minlength=offset+1)
   rowcounts.append({"distance_m":threshold,"hypothetical_shift_m":e,"components_with_any_diagnostic":int((counts[1:]>0).sum()),"components_fully_guarded":int((counts[1:]==total[1:]).sum()),"guarded_cells":int(counts.sum())})
   for i in range(1,offset+1):component_rows.append({"connectivity":conn,"component_id":i,"valid_cells":int(total[i]),"historical_inside_cells":int(inside[i]),"distance_m":threshold,"hypothetical_shift_m":e,"guarded_value_cells":int(counts[i])})
 parallel[str(conn)]={"components":offset,"valid_cells":int(total.sum()),"scenarios":rowcounts}
write_csv(V/"fine15_components_scenarios_private.csv",component_rows)
# Private diagnostic bands; no production values.
out=gdal.GetDriverByName('GTiff').Create(str(V/"road_choice_margins_10m.tif"),shape[1],shape[0],5,gdal.GDT_Float32,options=['COMPRESS=DEFLATE']);out.SetGeoTransform(g);out.SetProjection(ds.GetProjection())
for i,(a,name) in enumerate([(group_d,'nearest_different_ROSEN_N_m'),(value_d,'nearest_different_raw_value_m'),(gm,'distance_gap_distinct_ROSEN_N_m'),(vm,'distance_gap_distinct_raw_value_m'),(alt_value,'alternative_ROSEN_K_raw_no_unit')],1):
 x=np.full(shape,-9999,dtype=np.float32);x[ok]=a;b=out.GetRasterBand(i);b.SetNoDataValue(-9999);b.SetDescription(name);b.WriteArray(x)
out.SetMetadata({"STATUS":"DIAGNOSTIC_ONLY","PRICE_UNIT":"UNVERIFIED","DISTANCE_CUTOFF":"NONE_APPROVED","MODEL":"HYPOTHETICAL_QUERY_SHIFT_ONLY"});out=None
result={"stage":"ES-M02-A01","version":"0.2","inputs":manifest,"source_feature_count":len(ids),"distinct_nonempty_rosen_n":len(by_group),"inconsistent_raw_within_group":sum(len(x)>1 for x in by_group.values()),"subsegments":len(A),"crs_transform":t.description,"declared_accuracy_m":t.accuracy,"inside_cells":len(Q),"valid_total":int(valid.sum()),"baseline_nearest_distance_max_abs_error_m":maxerr,"brute_force_check":{"sample_n":len(checks),"max_abs_error_m_nearest_group_value":errs.tolist(),"pass":True},"initial_k_expansions":expanded,"road_group_gap_m":stat(gm),"raw_value_gap_m":stat(vm),"road_group_zero_gap_cells":int((gm<=1e-7).sum()),"raw_value_zero_gap_cells":int((vm<=1e-7).sum()),"hypothetical_shift_assumption":"Fixed-line Euclidean distances are 1-Lipschitz; e is a hypothetical query displacement, not actual datum accuracy bound. Strict margin >2e, distance +e <= hypothetical t. No scenario adopted.","parallel_component_scenarios":parallel,"production_price_count":0}
json.dump(result,open(P/"road_choice_summary.json","w"),indent=2,ensure_ascii=False);print(json.dumps({k:v for k,v in result.items() if k not in ["inputs","parallel_component_scenarios"]},indent=2),flush=True)
