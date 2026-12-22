from pathlib import Path
import hashlib,json,sys
p=Path('ES-M02-A01_v0.4');q='ES-M02-A01_v0.4/'
rows=[
('54','REVIEW','make_review_tiles.py','review_config.json','review_run.log','review_tile_summary.json','six_targeted_overlay_tiles',0),
('55','BOUNDARY','source_boundary_audit.py','source_boundary_config.json','source_boundary_run.log','source_boundary_summary.json','official_within_boundary_and_raster_consistent',0),
('56','BROAD-FAIL1','broad_local_alignment_attempt1.py','broad_local_attempts_config.json','broad_local_attempt1.log','broad_local_attempt1_pre_run_sha256.txt','failed_isotropic_assert_preserved_original_code',1),
('57','BROAD-FAIL2','broad_local_alignment_attempt2.py','broad_local_attempts_config.json','broad_local_attempt2.log','broad_local_attempt2_pre_run_sha256.txt','failed_strict_orthogonal_assert_preserved_original_code',1),
('58','BROAD','broad_local_alignment.py','broad_local_config.json','broad_local_run.log','broad_local_summary.json','three_convergent_local_hypotheses_no_adoption',0),
('59','SAMPLE','candidate_review.py','candidate_review_config.json','candidate_review_run.log','candidate_review_design.json','36_stratified_sample_review_panels',0),
('60','LABEL','candidate_labels.py','../private_v04/candidate_review/sample_selection_PRIVATE.json private_v04/candidate_review/visual_labels_PRIVATE.csv ES-M02-A01_v0.4/candidate_label_summary.json','candidate_labels_run.log','candidate_label_summary.json','AI_visual_16_route_15_nonroute_5_ambiguous',0),
('61','TRANSFER','fixed_transfer.py','fixed_transfer_config.json','fixed_transfer_run.log','fixed_transfer_summary.json','5893_paired_points_outside_reviewed_tiles_fixed_shift_diagnostic',0),
('62','HANDOFF','tool/make_handoffs.py','','tool/handoff_validation.log','tool/handoff_validation.json','6_actual_run_fingerprints_verified_REUSE',0),
('63','REPORT','build_report.py','','report_build.log','TECHNICAL_REPORT_JA.html','4_public_original_figures',0),
('64','STATIC','verify_report_static.py','TECHNICAL_REPORT_JA.html report_render_check/v04','report_validation.log','report_validation.json','4_svg_rendered_14_local_links_pass_browser_not_tested',0),
('65','PRIVREPORT','build_private_report.py','','private_report_build.log','private_report_validation.json','private_HTML_16_embedded_figures',0),
('66','PRIVCHECK','verify_private_report.py','','private_report_validation.json','private_report_validation.json','12_private_images_byte_equal',0),
('67','PACKAGE','package_private.py','','package_private.log','package_private.log','36_private_entries_crc_SHA_equal',0)]
runs=[]
for rid,sid,script,args,log,validation,decision,status in rows:
 arg=(q+args if args and not args.startswith('../') else args.removeprefix('../'))
 cmd=('/usr/bin/python3 '+q+script+' '+arg).strip()
 if rid=='64':cmd='QT_QPA_PLATFORM=offscreen '+cmd
 runs.append(dict(run_id='ES-M02-A01-R'+rid,script_id='ES-M02-A01-S-V04-'+sid,version='0.4.0',script=script,command=cmd,log=log,validation_ref=validation,decision=decision,exit_status=status,command_note='archived replay path for failed attempt; original executed as broad_local_alignment.py with then-current broad_local_config.json' if status else 'actual run command (log redirection omitted)'))
 for f in (script,log,validation):assert (p/f).is_file()
def rec(f):return {'path':str(f.relative_to(p)),'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'bytes':f.stat().st_size}
private=[]
for f in sorted(Path('private_delivery_v04').glob('*')):
 g=Path('private_readback_v04')/f.name;h=hashlib.sha256(f.read_bytes()).hexdigest();assert g.is_file() and hashlib.sha256(g.read_bytes()).hexdigest()==h
 private.append({'name':f.name,'sha256':h,'bytes':f.stat().st_size,'library_readback_byte_equal':True})
m={'stage':'ES-M02-A01','version':'0.4.0','date':'2026-12-22','base_commit':'bd41084e0c193fb7edeb379eed894320bc1740ab','tool_asset':'LIT-TOOL-ES-M02-001','startup':{'README.md':'1a3d5f63aa7235ae8a710dbb8106c4904fcf9344','MANAGEMENT_POLICY.md':'156a036f4986f03d66f57bf6e66580dae2e2d0cd','PROGRESS.md':'5f73c543aaa19e99ee9143731324d04a7a187a4a','previous_stage_map':'2382fcd0108eeeed55ce177a0592ae28ce0878ed'},'disposition_map':'tool/WORKFLOW_STAGE_MAP.json','previous_runs_reexecuted':0,'private_library':private,'runs':runs,'handoff':'tool/handoff_validation.json (private manifests included in ZIP; input/output SHA, versions, environment)','failed_versions':'two preserved assert failures; original bytes match pre-run SHA; fixed anisotropy and near orthogonality explicitly','formal_price_cells':0,'public_files':[rec(f) for f in sorted(p.rglob('*')) if f.is_file() and '__pycache__' not in f.parts and f.name!='RUN_MANIFEST.json']}
(p/'RUN_MANIFEST.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n');print('manifest',len(runs),'runs',len(m['public_files'])+1,'public files',len(private),'private readbacks')
