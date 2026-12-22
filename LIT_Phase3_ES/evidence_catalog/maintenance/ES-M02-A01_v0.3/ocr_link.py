from pathlib import Path
import json,sys,hashlib,zipfile,collections
import numpy as np
from osgeo import gdal,ogr
gdal.UseExceptions()
def sha(b):return hashlib.sha256(b).hexdigest()
def digest(p):
 b=Path(p).read_bytes();return {'name':Path(p).name,'sha256':sha(b),'bytes':len(b)}
def main():
 cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(cfg['private_out']);out.mkdir(parents=True,exist_ok=False)
 get=lambda k:json.loads(Path(cfg[k]).read_text())
 manifests=get('reconciliation');named=sorted([x for x in manifests if x['source_type']=='grid_named_webp'],key=lambda x:x['name'])
 assert [x['sha256'] for x in named]==get('named_aggregate')['input_sha256']['sources_sorted']
 placements=get('remosaic_placement');byname={x['name']:x for x in placements};bysha={x['sha256']:x for x in placements}
 png={x['name']:x for x in manifests if x['source_type']=='archive_png'};checks=[x for x in get('webp_png_checks') if x['ebina_byte_equal']]
 with zipfile.ZipFile(cfg['ebina_zip']) as z:
  e={Path(n).name:sha(z.read(n)) for n in z.namelist() if n.lower().endswith('.webp')}
 maps={'named':{},'ebina':{}}
 for i,m in enumerate(named,1):
  assert m['relative_diagnostic_agreement'];maps['named'][i]={'offset':m['candidate_mosaic_top_left_px'],'name':m['name'],'source_sha256':m['sha256'],'method':'relative_coarse_NCC'}
 for ch in checks:
  nm=ch['ebina_byte_equal'];assert e[nm]==ch['webp_sha256'] and ch['same_size']
  row=png[ch['png']];p=byname.get(ch['png'],bysha.get(row['sha256']));assert p is not None
  maps['ebina'][int(Path(nm).stem.split('-')[-1])]={'offset':p['refined_relative_px'],'name':nm,'source_sha256':e[nm],'method':'same_stem_WebP_and_refined_PNG'}
 assert len(maps['named'])==9 and len(maps['ebina'])==5
 m=gdal.Open(cfg['mosaic']);gt=m.GetGeoTransform();d=ogr.Open(cfg['candidate_vectors']);l=d.GetLayer(0);assert l.GetSpatialRef().IsSame(m.GetSpatialRef())
 rad=cfg['search_radius_m']
 def link(row,kind):
  o=maps[kind][row['image']];x,y=np.array([row['x'],row['y']])+np.array(o['offset'])
  assert 0<=x<m.RasterXSize and 0<=y<m.RasterYSize
  xx,yy=gdal.ApplyGeoTransform(gt,float(x)+.5,float(y)+.5);point=ogr.Geometry(ogr.wkbPoint);point.AddPoint_2D(xx,yy)
  l.SetSpatialFilterRect(xx-rad,yy-rad,xx+rad,yy+rad);l.ResetReading()
  found=[]
  for f in l:
   dist=f.GetGeometryRef().Distance(point)
   if dist<=rad:found.append({'id':f.GetField('candidate_id'),'color':f.GetField('color'),'distance_m':float(dist)})
  found.sort(key=lambda q:(q['distance_m'],q['id']))
  return {'image':row['image'],'mosaic_pixel_center':[float(x),float(y)],'relative_method':o['method'],'within_search_count':len(found),'nearest_candidates':found[:5],'second_nearest_gap_m':found[1]['distance_m']-found[0]['distance_m'] if len(found)>=2 else None}
 summaries={};private={}
 for kind in ('named','ebina'):
  src=get(kind+'_ocr');hits=[];review=[]
  for r in src['dedup']:
   q=link(r,kind);q['ocr_raw']=r['raw'];q['ocr_confidence']=r['confidence'];hits.append(q)
  for r in src['manual_sample_review']:
   q=link(r,kind);q['manual_text']=r['text'];q['OCR_nearest_exact_prior']=r['nearest_exact'];review.append(q)
  def stats(rows):
   distances=[r['nearest_candidates'][0]['distance_m'] for r in rows if r['nearest_candidates']]
   gaps=[r['second_nearest_gap_m'] for r in rows if r['second_nearest_gap_m'] is not None]
   return {'n':len(rows),'no_candidate_within_radius':sum(not r['nearest_candidates'] for r in rows),'one_candidate_within_radius':sum(r['within_search_count']==1 for r in rows),'multiple_candidates_within_radius':sum(r['within_search_count']>=2 for r in rows),'nearest_within_bands':{str(t):sum(d<=t for d in distances) for t in cfg['proximity_bands_m']},'nearest_distance_median_m':float(np.median(distances)) if distances else None,'second_gap_median_m_among_multiple':float(np.median(gaps)) if gaps else None}
  summaries[kind]={'image_count':len(maps[kind]),'reused_ocr_tokens':stats(hits),'reused_manual_truth_positions':stats(review),'previous_nearest_exact_label_count':sum(r['OCR_nearest_exact_prior'] for r in review),'review_position_near_candidate_not_road_truth':True}
  private[kind]={'positions':maps[kind],'ocr_candidates':hits,'manual_review':review}
 (out/'relative_ocr_candidate_links_PRIVATE.json').write_text(json.dumps(private,indent=2,ensure_ascii=False)+'\n')
 result={'version':cfg['version'],'input_manifest':[digest(cfg[k]) for k in ('mosaic','candidate_vectors','reconciliation','remosaic_placement','webp_png_checks','named_ocr','named_aggregate','ebina_ocr','ebina_zip')],'search_radius_m':rad,'results':summaries,'official_road_associations_adopted':0,'price_assignments_adopted':0,'notes':'No OCR rerun. Geometric near candidate only; neither label-to-road truth nor road identity verified. Named placement coarse; Ebina matched WebP same stem and PNG. Candidate radius is exploratory.'}
 assert sum(summaries[k]['reused_ocr_tokens']['n'] for k in summaries)==371
 Path(cfg['public_out'],'ocr_link_summary.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':main()
