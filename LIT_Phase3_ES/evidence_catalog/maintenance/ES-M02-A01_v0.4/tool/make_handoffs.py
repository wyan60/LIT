from pathlib import Path
import json,sys
from osgeo import gdal
import scipy,numpy
sys.path.insert(0,'ES-M02-A01_v0.3/tool')
from asset_gate import artifact,verify,disposition,fingerprint
r=Path.cwd();p=Path('ES-M02-A01_v0.4');out=Path('private_v04/handoffs');out.mkdir(exist_ok=False)
env={'python':sys.version.split()[0],'gdal':gdal.VersionInfo(),'numpy':numpy.__version__,'scipy':scipy.__version__}
specs=[
('R54','REVIEW','make_review_tiles.py','review_config.json','review','review_tile_summary.json',['mosaic','support','official','prior_samples'],'review','six targeted tiles, not probability sample'),
('R55','BOUNDARY','source_boundary_audit.py','source_boundary_config.json','source_boundary','source_boundary_summary.json',['official','boundary','mosaic','tiles'],'source_boundary','internal official geometry/municipality and raster diagnostic'),
('R58','BROAD','broad_local_alignment.py','broad_local_config.json','broad_local','broad_local_summary.json',['mosaic','official','blue','red','tiles'],'broad_alignment','three convergent local shape shifts; no correction adopted'),
('R59','SAMPLE','candidate_review.py','candidate_review_config.json','candidate_review','candidate_review_design.json',['mosaic','vectors','ocr_links'],'candidate_review','stratified rendering only'),
('R60','LABEL','candidate_labels.py','candidate_review_config.json','candidate_labels','candidate_label_summary.json',[],'','AI visual sample not independent truth'),
('R61','TRANSFER','fixed_transfer.py','fixed_transfer_config.json','fixed_transfer','fixed_transfer_summary.json',['mosaic','support','blue','red','samples','local_results','review_tiles'],'fixed_transfer','fixed translation transfer outside reviewed tiles; no production adoption')]
def a(path,role):return artifact(r,str(path),role,'private' if str(path).startswith('private') else 'public')
res=[]
for rid,stage,script,conf,stem,summary,keys,folder,decision in specs:
 cfg=json.loads((p/conf).read_text());s=a(p/script,'script');c=a(p/conf,'config')
 pre=p/(stem+'_pre_run_sha256.txt');assert s['sha256'] in pre.read_text()
 if stage!='LABEL':assert c['sha256'] in pre.read_text()
 inputs=[a(cfg[k],k) for k in keys]
 if stage=='BROAD':
  inputs += [a(f,f.name) for f in sorted(Path('private_v04/review').glob('*.npz'))]
 if stage=='LABEL':inputs=[a('private_v04/candidate_review/sample_selection_PRIVATE.json','sample'),a('private_v04/candidate_review/visual_labels_PRIVATE.csv','AI_review_notes')]
 outputs=[a(f,f.name) for f in sorted(Path('private_v04',folder).glob('*')) if f.is_file() and not (stage=='SAMPLE' and f.name=='visual_labels_PRIVATE.csv')] if folder else [a(p/summary,'aggregate')]
 m={'schema':'DM01-agent-handoff/0.1','stage':'ES-M02-A01-'+stage,'run_id':'ES-M02-A01-'+rid,'method_version':'0.4.0','environment':env,'policy_stamp':'diagnostic_only_no_price_no_threshold_approval','scripts':[s],'configs':[c],'inputs':inputs,'outputs':outputs,'logs':[a(p/(stem+'_run.log'),'run_log'),a(pre,'pre_run_hashes')],'validation':[a(p/summary,'summary')],'execution_status':'DIAGNOSTIC_PASS','exit_status':0,'scientific_adoption':'diagnostic_only','decision':decision,'known_limitations':[cfg.get('note',cfg.get('notes','diagnostic only'))]}
 m['fingerprint']=fingerprint(m);verify(r,m);assert disposition(r,m,[m])=='REUSE';f=out/(stage+'_HANDOFF_PRIVATE.json');f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
 res.append({'run_id':m['run_id'],'stage':m['stage'],'fingerprint':m['fingerprint'],'verified_inputs':len(inputs),'verified_outputs':len(outputs),'same_request_disposition':'REUSE','handoff_basename':f.name,'handoff_sha256':a(f,'handoff')['sha256'],'decision':decision})
(p/'tool/handoff_validation.json').write_text(json.dumps({'actual_runs_verified':len(res),'runs':res,'qualification':'byte evidence verified; not scientific or licensing approval'},indent=2)+'\n');print(json.dumps(res,indent=2))
