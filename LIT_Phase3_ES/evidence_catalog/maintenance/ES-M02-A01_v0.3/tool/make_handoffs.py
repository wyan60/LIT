from asset_gate import artifact,verify,disposition,fingerprint
from pathlib import Path
from osgeo import gdal
import scipy,numpy,json,sys
r=Path.cwd().resolve();base='ES-M02-A01_v0.3/';p=Path(base);out=Path('private_v03/handoffs');out.mkdir(exist_ok=False)
env={'python':sys.version.split()[0],'gdal':gdal.VersionInfo(),'numpy':numpy.__version__,'scipy':scipy.__version__}
specs=[
 ('COLOR-VECTOR','R43','color_vector',('mosaic','support','old_blue','old_red','old_audit'),'private_v03/color_vector','new candidate only; mask method differs from historical standalone mask, no price'),
 ('ALIGNMENT','R44','alignment',('mosaic','support','official','blue','red'),'private_v03/alignment','global displacement rejected: spatial holdout degraded; no shift applied'),
 ('OCR-LINK','R45','ocr_link',('mosaic','candidate_vectors','reconciliation','remosaic_placement','webp_png_checks','named_ocr','named_aggregate','ebina_ocr','ebina_zip'),'private_v03/ocr_link','relative candidate closeness only; no OCR rerun, no road ID or price adopted')]
res=[]
for stage,rid,stem,keys,folder,decision in specs:
 conf=base+stem+'_config.json';script=base+stem+'.py';log=base+stem+'_run.log';summary=base+stem+'_summary.json'
 cfg=json.loads(Path(conf).read_text());pre=base+stem+'_pre_run_sha256.txt'
 s=artifact(r,script,'script','public');c=artifact(r,conf,'configuration','public')
 for a in (s,c):
  assert any(line.split()[0]==a['sha256'] and line.split()[1]==a['path'] for line in Path(pre).read_text().splitlines()),'pre-run mismatch'
 m={'schema':'DM01-agent-handoff/0.1','stage':'ES-M02-A01-'+stage,'run_id':'ES-M02-A01-'+rid,'method_version':'0.3.0','environment':env,'policy_stamp':'diagnostic_only_no_price_no_threshold_approval','scripts':[s],'configs':[c],'inputs':[artifact(r,cfg[k],k,'private' if cfg[k].startswith('private') else 'public') for k in keys],'outputs':[artifact(r,str(x),x.name,'private') for x in sorted(Path(folder).rglob('*')) if x.is_file()],'logs':[artifact(r,log,'run_log','public'),artifact(r,pre,'pre_run_hashes','public')],'validation':[artifact(r,summary,'summary','public')],'execution_status':'DIAGNOSTIC_PASS','exit_status':0,'scientific_adoption':'diagnostic_only','decision':decision,'known_limitations':[cfg.get('notes',cfg.get('classification'))]}
 m['fingerprint']=fingerprint(m);verify(r,m);assert disposition(r,m,[m])=='REUSE'
 f=out/(stage+'_HANDOFF_PRIVATE.json');f.write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
 res.append({'run_id':m['run_id'],'stage':m['stage'],'fingerprint':m['fingerprint'],'verified_inputs':len(m['inputs']),'verified_outputs':len(m['outputs']),'code_config_pre_run_hash_match':True,'same_request_disposition':'REUSE','decision':decision,'handoff_basename':f.name,'handoff_sha256':artifact(r,str(f),'handoff')['sha256']})
(p/'tool/handoff_validation.json').write_text(json.dumps({'actual_runs_verified':len(res),'runs':res,'qualification':'execution evidence gate only; scientific approval and publication permissions independent'},indent=2,ensure_ascii=False)+'\n')
print(json.dumps(res,indent=2))
