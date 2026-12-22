from pathlib import Path
import hashlib,json
p=Path('ES-M02-A01_v0.3')
rows=[
('R42','ES-M02-A01-S-V03-RECOVER','0.3.0','tool/recover_originals.py','python ES-M02-A01_v0.3/tool/recover_originals.py','recovered/recovery.log','recovered/original_code_manifest.json','6_historic_original_code_files_no_replay'),
('R43','ES-M02-A01-S-V03-COLOR','0.3.0','color_vector.py','/usr/bin/python3 ES-M02-A01_v0.3/color_vector.py ES-M02-A01_v0.3/color_vector_config.json','color_vector_run.log','color_vector_summary.json','5708_candidates_raw_NULL'),
('R44','ES-M02-A01-S-V03-ALIGN','0.3.0','alignment.py','/usr/bin/python3 ES-M02-A01_v0.3/alignment.py ES-M02-A01_v0.3/alignment_config.json','alignment_run.log','alignment_summary.json','global_shift_rejected_holdout'),
('R45','ES-M02-A01-S-V03-OCRLINK','0.3.0','ocr_link.py','/usr/bin/python3 ES-M02-A01_v0.3/ocr_link.py ES-M02-A01_v0.3/ocr_link_config.json','ocr_link_run.log','ocr_link_summary.json','371_prior_OCR_reused_candidate_only'),
('R46','ES-M02-A01-S-V03-GATETEST','0.3.0','tool/test_asset_gate.py','python ES-M02-A01_v0.3/tool/test_asset_gate.py','tool/asset_gate_test.json','tool/asset_gate_test.json','10_synthetic_cases_pass'),
('R47','ES-M02-A01-S-V03-HANDOFF','0.3.0','tool/make_handoffs.py','/usr/bin/python3 ES-M02-A01_v0.3/tool/make_handoffs.py','tool/handoff_validation.log','tool/handoff_validation.json','3_actual_handoffs_verified_and_REUSE'),
('R48','ES-M02-A01-S-V03-PRIVFIG','0.3.0','make_private_figures.py','/usr/bin/python3 ES-M02-A01_v0.3/make_private_figures.py','private_figure_run.log','private_report_validation.json','2_private_figure_originals'),
('R49','ES-M02-A01-S-V03-REPORT','0.3.0','build_report.py','python ES-M02-A01_v0.3/build_report.py','report_validation.log','TECHNICAL_REPORT_JA.html','4_public_figures_generated'),
('R50','ES-M02-A01-S-V02-26','0.2.1','../ES-M02-A01_v0.2/verify_report_static.py','QT_QPA_PLATFORM=offscreen /usr/bin/python3 ES-M02-A01_v0.2/verify_report_static.py ES-M02-A01_v0.3/TECHNICAL_REPORT_JA.html report_render_check/v03','report_validation.log','report_validation.json','4_svg_15_local_links_pass'),
('R51','ES-M02-A01-S-V03-PRIVREPORT','0.3.0','build_private_report.py','python ES-M02-A01_v0.3/build_private_report.py','private_report_validation.json','private_report_validation.json','6_figures_including_private_maps'),
('R52','ES-M02-A01-S-V03-PRIVCHECK','0.3.0','verify_private_report.py','/usr/bin/python3 ES-M02-A01_v0.3/verify_private_report.py','private_report_validation.json','private_report_validation.json','2_private_figure_bytes_equal'),
('R53','ES-M02-A01-S-V03-PACKAGE','0.3.0','package_private.py','python ES-M02-A01_v0.3/package_private.py','package_private.log','package_private.log','13_private_zip_entries_sha_equal')]
runs=[dict(run_id='ES-M02-A01-'+rid,script_id=sid,version=v,script=script,command=cmd,log=log,validation_ref=result,decision=dec,exit_status=0) for rid,sid,v,script,cmd,log,result,dec in rows]
for r in runs:
 for k in ('script','log','validation_ref'):assert (p/r[k]).is_file(),r[k]
def rec(q):
 h=hashlib.sha256(q.read_bytes()).hexdigest();return {'path':str(q.relative_to(p)),'sha256':h,'bytes':q.stat().st_size}
private=[]
for f in sorted(Path('private_delivery_v03').glob('*')):
 q=Path('private_readback_v03')/f.name;sha=hashlib.sha256(f.read_bytes()).hexdigest();assert q.is_file() and hashlib.sha256(q.read_bytes()).hexdigest()==sha
 private.append({'name':f.name,'sha256':sha,'bytes':f.stat().st_size,'library_readback_byte_equal':True})
m={'stage':'ES-M02-A01','version':'0.3.0','date':'2026-12-22','base_commit':'99fbf9b46f1d5e886bbf9f90f1172216541436a2','tool_asset':'LIT-TOOL-ES-M02-001','startup':{'README.md':'ecfe14b71b82b7f1d801f0881c5a88d50156e4c5','MANAGEMENT_POLICY.md':'a370d00f8df2c0991416821dc53d0665f57ea73b','PROGRESS.md':'95e4616fbafba771c2040e34d5f2b7698d2ed92b'},'disposition_map':'tool/WORKFLOW_STAGE_MAP.json','existing_scripts_sha_verified':53,'prior_unregistered_script_recovery':'../ES-M02-A01_v0.1/verify_html.py','original_code_manifest':'recovered/original_code_manifest.json','previous_runs_reexecuted':0,'private_library':private,'runs':runs,'forensics':'original code recovery and new processing only; missing legacy extraction/initial mosaic scripts and original 9 point implementation are HOLD','formal_price_cells':0,'public_files':[rec(f) for f in sorted(p.rglob('*')) if f.is_file() and f.suffix!='.pyc' and '__pycache__' not in f.parts and f.name!='RUN_MANIFEST.json']}
(p/'RUN_MANIFEST.json').write_text(json.dumps(m,indent=2,ensure_ascii=False)+'\n');print(len(m['public_files'])+1,len(runs),private)
