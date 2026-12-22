import csv, hashlib, io, json, sys, zipfile
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import signal,ndimage
from osgeo import gdal,ogr,osr
c=json.load(open(sys.argv[1]));priv=Path(c['private_out']);pub=Path(c['public_out']);priv.mkdir(parents=True,exist_ok=True)
r=json.load(open(c['manifest']));z=zipfile.ZipFile(sorted(Path(c['archive_root']).glob('*.zip'))[0]); members={Path(s).name:s for s in z.namelist() if s.lower().endswith('.png') and not s.startswith('__MACOSX/')}
M=np.array(Image.open(c['mosaic']).convert('RGB')); H,W=M.shape[:2];gds=gdal.Open(c['georef']);gt=gds.GetGeoTransform();proj=gds.GetProjection()
def highpass(a):
 x=np.asarray(a,dtype=np.float64);return x-ndimage.gaussian_filter(x,2)
def score(a,b):
 h=highpass(a);t=highpass(b);t-=t.mean();den=float(np.linalg.norm(t));ph,pw=t.shape
 if den<1e-8:return None
 n=signal.fftconvolve(h,t[::-1,::-1],mode='valid'); I=np.pad(h.cumsum(0).cumsum(1),((1,0),(1,0)));Q=np.pad((h*h).cumsum(0).cumsum(1),((1,0),(1,0)));s=I[ph:,pw:]-I[:-ph,pw:]-I[ph:,:-pw]+I[:-ph,:-pw];ss=Q[ph:,pw:]-Q[:-ph,pw:]-Q[ph:,:-pw]+Q[:-ph,:-pw];dn=np.sqrt(np.maximum(ss-s*s/(ph*pw),0));sc=np.full(dn.shape,-1.0);ok=dn> max(den*.05,1e-6);sc[ok]=n[ok]/(dn[ok]*den);return sc.clip(-1,1)
gray=np.asarray(Image.fromarray(M).convert('L'));S=np.zeros((H,W,3),dtype=np.uint16);N=np.zeros((H,W),dtype=np.uint8)
seen=set();rows=[];over_sum=0.;over_count=0;source_cmp_sum=0.;source_cmp_count=0
for rec in r:
 if rec['source_type']!='archive_png' or rec['sha256'] in seen:continue
 seen.add(rec['sha256']); b=z.read(members[rec['name']]);assert hashlib.sha256(b).hexdigest()==rec['sha256']
 im=Image.open(io.BytesIO(b)).convert('RGB');a=np.array(im);gr=np.array(im.convert('L'));w,h=im.size;tx,ty=rec['candidate_mosaic_top_left_px'];ph=pw=c['patch_size_px'];q=c['search_px'];choices=[]
 for fx,fy in c['patch_centers']:
  px=round(fx*w-pw/2);py=round(fy*h-ph/2);x0=max(tx+px-q,0);y0=max(ty+py-q,0);x1=min(tx+px+pw+q,W);y1=min(ty+py+ph+q,H)
  if x1-x0<pw or y1-y0<ph:continue
  sc=score(gray[y0:y1,x0:x1],gr[py:py+ph,px:px+pw])
  if sc is None:continue
  yy,xx=np.unravel_index(np.argmax(sc),sc.shape); choices.append((int(x0+xx-px),int(y0+yy-py),float(sc[yy,xx])))
 valid=[v for v in choices if v[2]>.55]
 # No auto acceptance; all positions diagnostic. Coarse position fallback only if no suitable 2 local matches.
 if len(valid)>=2:
  rx,ry=(round(float(i)) for i in np.median(np.array(valid)[:,:2],axis=0));method='median_native_patch_refinement'
 else:
  rx,ry=tx,ty;method='coarse_relative_fallback'
 x0=max(rx,0);y0=max(ry,0);x1=min(rx+w,W);y1=min(ry+h,H);assert x1>x0 and y1>y0
 sub=a[y0-ry:y1-ry,x0-rx:x1-rx];oldn=N[y0:y1,x0:x1];olds=S[y0:y1,x0:x1]; overlap=oldn>0
 if overlap.any():
  oldmean=olds[overlap].astype(np.float32)/oldn[overlap,None]; ovdiff=np.abs(sub[overlap].astype(np.float32)-oldmean)
  over_sum+=float(ovdiff.sum(dtype=np.float64));over_count+=int(ovdiff.size)
 delta=np.abs(sub.astype(np.int16)-M[y0:y1,x0:x1].astype(np.int16));source_cmp_sum+=float(delta.sum(dtype=np.float64));source_cmp_count+=int(delta.size)
 olds+=sub;oldn+=1
 rows.append({'name':rec['name'],'sha256':rec['sha256'],'coarse_relative_px':[tx,ty],'refined_relative_px':[rx,ry],'patch_candidate_positions':choices,'method':method,'source_to_existing_mosaic_meanAbs_rgb':float(delta.mean()),'clipped_to_canvas':bool((x1-x0)!=(w) or (y1-y0)!=h),'overlapping_existing_blend_pixels':int(overlap.sum())})
 print('remosaic',len(rows),'method',method,'dxdy',rx-tx,ry-ty,'valid patches',len(valid),flush=True)
assert len(seen)==40
support=N>0;count=np.bincount(N.ravel());R=np.full_like(M,255);chunks=256;errsum=0.;err_sqsum=0.;npix=0
for y in range(0,H,chunks):
 ya=min(H,y+chunks);cN=N[y:ya];cS=S[y:ya];mask=cN>0;rt=R[y:ya];rt[mask]=np.rint(cS[mask].astype(np.float32)/cN[mask,None]).astype(np.uint8)
 d=np.abs(rt[mask].astype(np.int16)-M[y:ya][mask].astype(np.int16)).astype(np.float32)
 errsum+=float(d.sum(dtype=np.float64));err_sqsum+=float((d*d).sum(dtype=np.float64));npix+=d.size
# actual image support within fixed mosaic canvas rasterized grid footprint
sr=osr.SpatialReference();sr.ImportFromEPSG(4326);sr.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER);ut=osr.SpatialReference();ut.ImportFromEPSG(32654);ut.SetAxisMappingStrategy(osr.OAMS_TRADITIONAL_GIS_ORDER);t=osr.CoordinateTransformation(sr,ut)
gd=json.load(open(c['grid']));mem=ogr.GetDriverByName('Memory').CreateDataSource('tmp');lyr=mem.CreateLayer('grid',ut,ogr.wkbMultiPolygon)
for f in gd['features']:
 g=ogr.CreateGeometryFromJson(json.dumps(f['geometry']));g.Transform(t);ft=ogr.Feature(lyr.GetLayerDefn());ft.SetGeometry(ogr.ForceToMultiPolygon(g));lyr.CreateFeature(ft)
maskds=gdal.GetDriverByName('MEM').Create('',W,H,1,gdal.GDT_Byte);maskds.SetGeoTransform(gt);maskds.SetProjection(proj);gdal.RasterizeLayer(maskds,[1],lyr,burn_values=[1]);gmask=maskds.ReadAsArray()>0
grid_pixels=int(gmask.sum());grid_supported=int((gmask&support).sum())
# Private TIFF mosaic and support; mark invalid pixels white and zero support. Dataset description clearly diagnostic.
driver=gdal.GetDriverByName('GTiff');options=['COMPRESS=DEFLATE','PREDICTOR=2','TILED=YES']
out=driver.Create(str(priv/'remosaic_40_unique_DIAGNOSTIC_PRIVATE.tif'),W,H,3,gdal.GDT_Byte,options);out.SetGeoTransform(gt);out.SetProjection(proj);out.SetMetadataItem('STATUS','MOSAIC_RELATIVE_DIAGNOSTIC_NOT_INDEPENDENT_GEOREREFERENCE');out.SetMetadataItem('BLEND','ARITHMETIC_MEAN_UNMASKED_RGB');
for i in range(3):out.GetRasterBand(i+1).WriteArray(R[:,:,i]);out.GetRasterBand(i+1).SetColorInterpretation([gdal.GCI_RedBand,gdal.GCI_GreenBand,gdal.GCI_BlueBand][i])
out.FlushCache();out=None
out=driver.Create(str(priv/'remosaic_pixel_support_DIAGNOSTIC_PRIVATE.tif'),W,H,1,gdal.GDT_Byte,options);out.SetGeoTransform(gt);out.SetProjection(proj);out.GetRasterBand(1).WriteArray(N);out.GetRasterBand(1).SetNoDataValue(0);out.FlushCache();out=None
preview=Image.fromarray(R);preview.thumbnail((1300,1300));preview.save(priv/'remosaic_preview_PRIVATE.jpg',quality=87)
support_img=Image.fromarray(np.minimum(N.astype(np.uint16)*35,255).astype(np.uint8));support_img.thumbnail((1300,1300));support_img.save(priv/'remosaic_support_preview_PRIVATE.png')
json.dump(rows,open(priv/'remosaic_placement_manifest_PRIVATE.json','w'),indent=2,ensure_ascii=False)
shifts=[np.linalg.norm(np.array(x['refined_relative_px'])-np.array(x['coarse_relative_px'])) for x in rows]
summary={'version':'0.2.1','unique_png':len(seen),'relative_native_refined':sum(x['method']=='median_native_patch_refinement' for x in rows),'fallback_n':sum(x['method']=='coarse_relative_fallback' for x in rows),'refinement_shift_px_median':float(np.median(shifts)),'refinement_shift_px_max':float(max(shifts)),'mosaic_canvas_pixels':W*H,'supported_pixels':int(support.sum()),'overlap_pixels_two_or_more':int((N>=2).sum()),'support_count_histogram':{str(i):int(v) for i,v in enumerate(count)},'max_support':int(N.max()),'grid_union_raster_pixels_within_canvas':grid_pixels,'grid_union_supported_pixels_within_canvas':grid_supported,'grid_pixel_support_percent_within_canvas':100*grid_supported/grid_pixels,'overlap_source_vs_previous_blend_MAE_rgb_0_255':over_sum/over_count,'source_vs_existing_mosaic_MAE_rgb_0_255':source_cmp_sum/source_cmp_count,'remosaic_meanblend_vs_existing_MAE_rgb_0_255':errsum/npix,'remosaic_meanblend_vs_existing_RMSE_rgb_0_255':float(np.sqrt(err_sqsum/npix)),'source_images_clipped_to_fixed_canvas_count':sum(x['clipped_to_canvas'] for x in rows),'notes':c['notes']+' Grid pixel support raster check uses existing canvas and georef, not independent accuracy or valid road coverage.'}
json.dump(summary,open(pub/'remosaic_summary.json','w'),indent=2,ensure_ascii=False);print(json.dumps(summary,indent=2,ensure_ascii=False))
