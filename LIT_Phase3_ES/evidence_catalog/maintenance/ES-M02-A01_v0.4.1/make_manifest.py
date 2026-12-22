from pathlib import Path
import json,hashlib
p=Path('ES-M02-A01_v0.4.1');q=str(p)+'/'
def rec(f):return {'path':str(f.relative_to(p)),'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'bytes':f.stat().st_size}
rows=[
('68','ES-M02-A01-S-V041-FAIL','0.4.1','tile_review_attempt1.py','/usr/bin/python3 '+q+'tile_review_attempt1.py '+q+'tile_review_config.json','tile_review_attempt1.log','attempt1_pre_run_sha256.txt','empty_boundary_geometry_failure_preserved_original_code_partial_tile05_same_bytes',1),
('69','ES-M02-A01-S-V041-REVIEW','0.4.1','tile_review.py','/usr/bin/python3 '+q+'tile_review.py '+q+'tile_review_config.json','tile_review_run.log','tile_review_summary.json','two_tile_municipal_conditioned_diagnostic_no_new_search',0),
('70','ES-M02-A01-S-V041-REPORT','0.4.1','build_report.py','/usr/bin/python3 '+q+'build_report.py','report_build.log','TECHNICAL_REPORT_JA.html','one_public_figure_two_private_panels',0),
('71','ES-M02-A01-S-V04-STATIC','0.4.0','../ES-M02-A01_v0.4/verify_report_static.py','QT_QPA_PLATFORM=offscreen /usr/bin/python3 ES-M02-A01_v0.4/verify_report_static.py '+q+'TECHNICAL_REPORT_JA.html report_render_check/v041','report_validation.log','report_validation.json','svg_render_six_links_static_browser_unverified',0),
('72','ES-M02-A01-S-V041-HANDOFF','0.4.1','tool/handoff_and_package.py','/usr/bin/python3 '+q+'tool/handoff_and_package.py','tool/handoff_validation.log','tool/handoff_validation.json','gate_actual_REUSE_two_private_images_four_archive_files_byte_verified',0)]
runs=[dict(run_id='ES-M02-A01-R'+rid,script_id=sid,version=v,script=script,command=cmd,log=log,validation_ref=val,decision=dec,exit_status=status) for rid,sid,v,script,cmd,log,val,dec,status in rows]
runs[0]['command_note']='Archived path (original filename tile_review.py when first run); run in fresh output folder.'
private=[]
for f in sorted(Path('private_delivery_v041').glob('*')):
 g=Path('private_readback_v041',f.name);h=hashlib.sha256(f.read_bytes()).hexdigest();assert h==hashlib.sha256(g.read_bytes()).hexdigest()
 private.append({'name':f.name,'sha256':h,'bytes':f.stat().st_size,'library_readback_byte_equal':True})
m={'stage':'ES-M02-A01','version':'0.4.1','date':'2026-12-22','base_commit':'6354364520f7f5b2229a2ef5a3ff91342aaacb3c','startup':{'README.md':'1a3d5f63aa7235ae8a710dbb8106c4904fcf9344','MANAGEMENT_POLICY.md':'156a036f4986f03d66f57bf6e66580dae2e2d0cd','PROGRESS.md':'b09d6544a6e617214704decde4f915eceddffe4a','workflow':'e870f2d3ecf5ac227823f47d86731a101e069025'},'private_library':private,'runs':runs,'previous_runs_reexecuted':0,'new_searches':0,'formal_price_cells':0,'public_files':[rec(f) for f in sorted(p.rglob('*')) if f.is_file() and f.name!='RUN_MANIFEST.json' and '__pycache__' not in f.parts]}
(p/'RUN_MANIFEST.json').write_text(json.dumps(m,indent=2,ensure_ascii=False)+'\n');print(len(m['public_files'])+1,'public files,',len(runs),'runs')
