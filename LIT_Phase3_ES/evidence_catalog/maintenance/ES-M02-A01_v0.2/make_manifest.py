from pathlib import Path
import hashlib,json,platform,sys
p=Path(__file__).parent
r=[
('image_reconcile/reconcile.py','image_reconcile/reconcile_run.log','image_reconcile/reconcile_INVALID_NCC_summary.json.partial','0.2','invalid_NCC_range_rejected','nonzero_or_invalid'),
('image_reconcile/reconcile_v021.py','image_reconcile/reconcile_v021_run.log','image_reconcile/reconcile_summary.json','0.2.1','relative_match_50_of_50','0'),
('image_reconcile/recalc_matched_coverage.py','image_reconcile/matched_coverage_run.log','image_reconcile/matched_coverage_summary.json','0.2.1','relative_coverage_diagnostic','0'),
('image_reconcile/manifest_figures_v021.py','image_reconcile/manifest_figures_run.log','image_reconcile/image_input_run_manifest.json','0.2.1','figure_and_manifest','0'),
('image_reconcile/remosaic_v021.py','image_reconcile/remosaic_run.log','image_reconcile/remosaic_summary.json','0.2.1','40_unique_remosaic_pixel_support','0'),
('crs_boundary/try_sources.sh','crs_boundary/source_access.log','crs_boundary/manifest.json','0.2','official_source_retrieved','see_log'),
('crs_boundary/mesh_requirements.py','crs_boundary/mesh_retrieval_log.json','crs_boundary/manifest.json','0.2','mesh_requirements_recorded','0'),
('crs_boundary/tky_grid_diagnostic.py','crs_boundary/tky_grid_diagnostic.log','crs_boundary/tky_grid_summary.json','0.2','initial_diagnostic','0'),
('crs_boundary/official_parameter_validate.py','crs_boundary/official_parameter_validate.log','crs_boundary/official_parameter_validation.json','0.2','126_mesh_rows_equal','0'),
('crs_boundary/verified_official_roads.py','crs_boundary/verified_official_roads.log','crs_boundary/verified_roads_summary.json','0.2','13882_WKB_equal','0'),
('crs_boundary/gsi_api_check.py','crs_boundary/gsi_api_check.log','crs_boundary/gsi_api_check_summary.json','0.2','partial_2_of_3_not_full','partial'),
('crs_boundary/gsi_api_recheck_v02.py','crs_boundary/gsi_api_recheck_v02.log','crs_boundary/gsi_api_recheck_v02_summary.json','0.2.1','synthetic_3_of_3','0'),
('sensitivity/road_choice_v02.py','sensitivity/run.log','sensitivity/road_choice_summary.json','0.2','80_point_bruteforce_old_transform','0'),
('modern_grid/recompute.py','modern_grid/run.log','modern_grid/modern_grid_result.json','0.2.1','80_point_bruteforce_modern_boundary','0'),
('modern_sensitivity/road_choice_v021.py','modern_sensitivity/run.log','modern_sensitivity/road_choice_summary.json','0.2.1','80_point_bruteforce_40_scenarios','0'),
('ocr/anchored_ocr.py','ocr/anchored_ocr.log','ocr/anchored_ocr_aggregate.json','0.2','heldout_20_percent_not_adopted','0'),
('ocr/blind_ocr.py','ocr/blind_ocr.log','ocr/blind_ocr_aggregate.json','0.2','selected_32_percent_not_adopted','0'),
('ocr/named_ocr.py','ocr/named_ocr.log','ocr/named_ocr_aggregate.json','0.2','selected_20_percent_not_adopted','0'),
('ocr/render_ocr_review.py','ocr/render_ocr_review.log','ocr/ocr_review.svg','0.2','figure_generated','0'),
('viewer/build_overlay.py','viewer/build_overlay.log','viewer/overlay_validation.json','0.2','32_scenario_diagnostic','0'),
('viewer/test_overlay.mjs','viewer/test_overlay.json','viewer/test_overlay.json','0.2','stub_pass','0'),
('viewer_v021/build_overlay_v021.py','viewer_v021/build_overlay.log','viewer_v021/overlay_validation.json','0.2.1','40_scenario_count_agreement','0'),
('viewer_v021/test_overlay_v021.mjs','viewer_v021/test_overlay.json','viewer_v021/test_overlay.json','0.2.1','40_scenario_stub_pass','0'),
('viewer_v021/build_offline_preview.py','viewer_v021/offline_preview_test.json','viewer_v021/offline_preview_test.json','0.2.1','offline_preview_generated','0'),
('viewer_v021/test_offline_preview.mjs','viewer_v021/offline_preview_test.json','viewer_v021/offline_preview_test.json','0.2.1','40_scenario_vm_stub_pass','0'),
('build_report.py','report_validation.log','TECHNICAL_REPORT_JA.html','0.2.1','report_generated','0'),
('verify_report_static.py','report_validation.log','report_validation.json','0.2.1','4_svg_rendered_20_local_links','0'),
('build_private_report.py','private_report_validation.json','private_report_validation.json','0.2.1','8_embedded_figures','0'),
('verify_private_report.py','private_report_validation.json','private_report_validation.json','0.2.1','private_4_images_original_bytes_equal','0'),
('make_private_figures.py','private_report_validation.json','private_report_validation.json','0.2.1','diagnostic_maps_generated','0'),
('package_private.py','package_private.log','package_private.log','0.2.1','584_sha_verified','0')]
def rec(f):return {'path':str(f.relative_to(p)),'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'bytes':f.stat().st_size}
runs=[{'run_id':f'ES-M02-A01-R{i:02d}','script':s,'version':v,'log':l,'result':o,'validation':val,'exit':e} for i,(s,l,o,v,val,e) in enumerate(r,11)]
for q in runs:
 for k in ('script','log','result'):assert (p/q[k]).is_file(),q[k]
# Non-public bytes remain in Library. Metadata only.
private=[]
for f in sorted(Path('private_delivery_v02').glob('*')):
 d={'name':f.name,'sha256':hashlib.sha256(f.read_bytes()).hexdigest(),'bytes':f.stat().st_size}
 back=Path('private_readback_v02')/f.name
 d['library_readback_byte_equal']=back.is_file() and hashlib.sha256(back.read_bytes()).hexdigest()==d['sha256']
 private.append(d)
m={'stage':'ES-M02-A01','version':'0.2.1','date':'2026-12-22','resume_from_commit':'ccb057c1ed813130715095dde89a58c5fd61af6c','master_startup':{'README.md':'ecfe14b71b82b7f1d801f0881c5a88d50156e4c5','MANAGEMENT_POLICY.md':'a370d00f8df2c0991416821dc53d0665f57ea73b'},'execution':'manual inline plus delegated parallel audits; Mac direct access unavailable','input_manifests':['image_reconcile/image_input_run_manifest.json','crs_boundary/manifest.json','modern_grid/modern_grid_result.json','modern_sensitivity/road_choice_summary.json','ocr/anchored_ocr_aggregate.json','ocr/blind_ocr_aggregate.json','ocr/named_ocr_aggregate.json'],'runs':runs,'private_library':private,'production_price_cells':0,'new_mosaic_color_vector_reextraction':'not run, next stage (old candidate layer retained but not adopted)','thresholds':'diagnostic only; unit and production thresholds not approved','public_files':[rec(f) for f in sorted(p.rglob('*')) if f.is_file() and f.name!='RUN_MANIFEST.json' and f.suffix not in ('.png','.pyc')]}
(p/'RUN_MANIFEST.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
print(len(runs),'runs',len(m['public_files']),'other public files',private)
