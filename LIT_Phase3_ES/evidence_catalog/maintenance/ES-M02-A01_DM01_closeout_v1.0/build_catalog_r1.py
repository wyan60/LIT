"""Create private full inventory and public non-spatial indexes; no GIS or OCR computation."""
from pathlib import Path
import csv,json,hashlib,re,collections,sys,zipfile
from html import escape
import base64
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path('ES-M02-A01_DM01_closeout_v1.0');o=Path('private_DM01_closeout');pub=p/'public';pub.mkdir(exist_ok=True)
def rows(n):return list(csv.DictReader((o/n).open()))
def csvout(q,rs):
 with q.open('w',newline='',encoding='utf8') as f:
  w=csv.DictWriter(f,fieldnames=list(rs[0]));w.writeheader();w.writerows(rs)
def hashp(q):return hashlib.sha256(q.read_bytes()).hexdigest()
s=json.loads((o/'inventory_summary.json').read_text());verified=json.loads((o/'github_duplicate_check.json').read_text());assert len(verified)==12 and all(x['match'] for x in verified)
dups={x['path']:x for x in verified};missing=[r for r in rows('unarchived_file_register_PRIVATE.csv') if r['path'] not in dups];assert len(missing)==15
receipt=json.loads((o/'library_metadata_receipts_PRIVATE.json').read_text());assert len(receipt)==16 and all(r['match_count']==1 for r in receipt)
frozen=json.loads((o/'frozen_v080_check.json').read_text());assert len(frozen)==23 and all(r['match'] for r in frozen)
supplement='ES-M02-A01_PRIVATE_DM01_recovered_intermediates_v1.0.zip'
# Preserve new bytes only; aliases to existing GitHub / Library archives remain in index.
for r in missing:r['supplement_member']='recovered/'+r['path']
csvout(o/'recovery_register_PRIVATE.csv',missing)
full=rows('scoped_file_register_PRIVATE.csv');by_missing={x['path']:x for x in missing}
for r in full:
 if int(r['archive_hits']):r['final_locator']=r['archive_locator'];r['final_status']='existing_archive_REUSE'
 elif r['path'] in dups:r['final_locator']=dups[r['path']]['github_path'];r['final_status']='existing_GitHub_readback_REUSE'
 else:r['final_locator']=supplement+'::'+by_missing[r['path']]['supplement_member'];r['final_status']='recovery_NEW'
csvout(o/'complete_scoped_file_register_PRIVATE.csv',full)
# Actual archived code IDs. Preserve already-existing v0.8.0 IDs, no duplicate registry entries.
v080={'build_surface.py':'SURFACE','build_parcels.py':'PARCEL','build_report.py':'REPORT0','build_report_r1.py':'REPORT1','build_report_r2.py':'REPORT2','build_report_r3.py':'REPORT3','package_delivery.py':'PACKAGE'}
def script_id(v,n):
 if v=='0.8.0':return 'ES-M02-A01-S-V080-'+v080[n]
 tag='V08P' if v=='0.8-preflight' else 'V'+''.join(v.split('.')).ljust(3,'0')
 return 'ES-M02-A01-S-HIST-'+tag+'-'+re.sub('[^A-Z0-9]+','_',Path(n).stem.upper())
reg=[];runs=[];configs=[]
for r in rows('script_register_PRIVATE.csv'):
 v=r['version'];n=r['script'];sid=script_id(v,n);code=Path(r['code_locator']);c=next((code.parent/nm for nm in ('config.json','inputs.json') if (code.parent/nm).exists()),None)
 log=r['log_member'];lf=next((code.parent/Path(log).name for _ in [0] if log),'')
 is_fail=r['run_evidence']=='archived_code_with_failure_log'
 ev='failure_traceback' if is_fail else 'log_output_present' if log and Path(lf).stat().st_size else 'empty_log' if log else 'no_matching_log'
 status='legacy_version_retain' if v!='0.8.0' and not is_fail else 'failed_preserve_do_not_run' if is_fail else 'registered_v080'
 reg.append({'script_id':sid,'version':v,'script':n,'archive':r['archive'],'member':r['member'],'sha256':r['sha256'],'bytes':r['bytes'],'archive_local_byte_equal':'yes','config_member':str(Path(r['member']).parent/c.name) if c else '', 'config_sha256':hashp(c) if c else '', 'log_member':log,'log_sha256':r['log_sha256'],'run_evidence':ev,'disposition':status})
 if log:runs.append({'script_id':sid,'version':v,'log_member':log,'log_sha256':r['log_sha256'],'evidence':ev,'exit_status':'not_recorded_in_log' if v!='0.8.0' else 'see_existing_v080_manifest','archive':r['archive']})
 assert r['byte_equal_local']=='True'
for d in sorted({Path(x['code_locator']).parent for x in rows('script_register_PRIVATE.csv')}):
 cfg=next((d/name for name in ('inputs.json','config.json') if (d/name).is_file()),None)
 if not cfg:continue
 vals=json.loads(cfg.read_text());refs=[]
 for k,v in vals.items():
  if not isinstance(v,str) or ('/' not in v and not re.search(r'\.(tif|gpkg|zip|csv|json|npz|shp|png)$',v)):continue
  f=Path(v)
  refs.append({'key':k,'locator':v,'exists_now':f.exists(),'kind':'file' if f.is_file() else 'directory' if f.is_dir() else 'unresolved/non-file','sha256_current':hashp(f) if f.is_file() else None,'bytes_current':f.stat().st_size if f.is_file() else None})
 configs.append({'version_dir':d.name,'config':str(cfg),'sha256':hashp(cfg),'current_reference_snapshot':refs,'warning':'current path hashes are retrospective; not as-run proof; output paths and directories not treated as original inputs'})
(o/'retrospective_config_reference_inventory_PRIVATE.json').write_text(json.dumps(configs,indent=2,ensure_ascii=False))
csvout(pub/'SCRIPT_MEMBER_REGISTER.csv',reg);csvout(pub/'RUN_LOG_MEMBER_REGISTER.csv',runs)
arc=rows('archive_register_PRIVATE.csv');csvout(pub/'ARCHIVE_REGISTER.csv',arc)
# Versioned workflow history; current accepted workflow is distinguished from earlier diagnostic alternatives.
hist=[
('0.5','53 image fragments; 13935 integrated lines','manual label/road review and original diagnostic surface','0.5.1','historical_intermediate'),
('0.5.1','82 image fragments; 13964 integrated lines','add eight gap panels; reuse official grid','0.6','historical_surface'),
('0.6','372 numeric hypotheses; 344 nonconflicting road proposals','oriented scan and candidate review','0.6.1','historical_intermediate'),
('0.6.1','488 numeric hypotheses; 382 nonconflicting road proposals','supplement and link review','0.6.2','historical_intermediate'),
('0.6.2','424 nonconflicting road proposals','blue stroke/ink and link refinement','0.7','historical'),
('0.7','318 diagnostic text; 480 road proposals','oriented pending boxes and OCR review','0.7.1','historical'),
('0.7.1','357 diagnostic text; 531 road fragments','native capture holding recovery','0.7.2','historical'),
('0.7.2','375 diagnostic text; 553 road fragments; 535 corroborated and 18 held','priority/holding audit and template review','0.7.3 and 0.8.0','REUSE_current_extraction'),
('0.7.3','relative QGIS frame passed user inspection','fixed shift without resampling; exact-copy raster','0.8.0','REUSE_current_alignment'),
('0.8-preflight','188488 parcel polygons; CRS hypothesis','parcel source audit only','0.8.0','REUSE_current_preflight'),
('0.8.0','14417 integrated segments; 167245 diagnostic cells; 10037 parcels','incremental nearest-road and parcel proxy; Z03/Fine15','none_frozen','FROZEN_diagnostic_not_production')]
hr=[dict(version=v,output_aggregate=x,stage=y,successor=z,decision=st) for v,x,y,z,st in hist];csvout(pub/'VERSION_LINEAGE.csv',hr)
# Explicit reusable computational stages: lookup script IDs by same candidate member.
def ids(v,*names):return [script_id(v,n) for n in names]
st=[
{'stage':'T01','name':'capture grid / Viewer handoff','script_ids':['ES-M02-A01-S-REC-GRID','ES-M02-A01-S-REC-VIEWERGRID','ES-M02-A01-S-REC-VIEWERCENTER','ES-M02-A01-S-REC-VIEWERHTML'],'action':'REUSE','output':'capture grid and actual image manifest','hold':'Mac live viewer rollout and capture-center ground truth'},
{'stage':'T02','name':'single image registration','script_ids':['ES-M02-A01-S-REC-REGISTER'],'action':'REUSE','output':'relative image registration','hold':'original nine-control implementation/in-situ GCP incomplete'},
{'stage':'T03','name':'deduplication / mosaic / support','script_ids':['ES-M02-A01-S-V02-13','ES-M02-A01-S-V02-11','ES-M02-A01-S-V02-14'],'action':'REUSE','output':'v0.2.1 remosaic and support','hold':'initial raw mosaic original code not recovered'},
{'stage':'T04','name':'color masks / skeleton / vector candidates','script_ids':['ES-M02-A01-S-REC-VECTOR','ES-M02-A01-S-V03-COLOR'],'action':'REUSE','output':'v0.3 candidate vector and masks','hold':'original standalone mask code not found'},
{'stage':'T05','name':'official and relative frame alignment','script_ids':['ES-M02-A01-S-V03-ALIGN']+ids('0.7.3','align_frames.py','compact_exact_copy.py'),'action':'REUSE','output':'v0.7.3 fixed-frame TIFF; v0.7.2 GPKG for analysis','hold':'absolute position, not same as relative QGIS user PASS'},
{'stage':'T06a','name':'road-oriented OCR / supplemental OCR / stroke links','script_ids':ids('0.6','scan.py','link_review.py')+ids('0.6.1','supplement.py','link_review.py')+ids('0.6.2','stroke_refine.py','support_audit.py'),'action':'REUSE','output':'historical v0.6.2 review register','hold':'all road label truth not independently verified'},
{'stage':'T06b','name':'pending OCR / native captures / template / holds','script_ids':ids('0.7','pending_box_ocr.py','finalize_pending.py')+ids('0.7.1','native_patch_ocr.py','finalize_holds.py')+ids('0.7.2','final_round_ocr.py','digit_template_validation.py','digit_template_trial.py','finalize_last_round.py'),'action':'REUSE','output':'v0.7.2 535 corroborated proposals and 18 HOLD; no OCR redo','hold':'remaining OCR and semantic holds not reopened'},
{'stage':'T07','name':'official datum and municipal boundary','script_ids':['ES-M02-A01-S-V02-06','ES-M02-A01-S-V02-09','ES-M02-A01-S-V02-17'],'action':'REUSE','output':'official verified geographic representation and prior grid','hold':'currency/unit and licence not approved'},
{'stage':'T08','name':'diagnostic grid sensitivity and prior 10m output','script_ids':['ES-M02-A01-S-V080-SURFACE'],'action':'REUSE','output':'v0.8.0 10m proxy + distance and provenance; Z03/Fine15','hold':'distance cutoff / revised 16 classification / homogeneous polygon evaluation'},
{'stage':'T09','name':'price integration and parcel comparison','script_ids':ids('0.8-preflight','parcel_audit.py')+['ES-M02-A01-S-V080-SURFACE','ES-M02-A01-S-V080-PARCEL'],'action':'REUSE_FROZEN_DIAGNOSTIC','output':'v0.8.0 road, parcel GPKG and TIF','hold':'production price, absolute parcel position, frontage, threshold, unit; no new calculation'},
{'stage':'T10','name':'diagnostic viewer export','script_ids':['ES-M02-A01-S-V02-31','ES-M02-A01-S-V02-32','ES-M02-A01-S-V02-30'],'action':'HOLD_PRODUCTION','output':'old diagnostic overlays retained','hold':'main Viewer v0.8.0 integration not executed'},
{'stage':'T11','name':'agent handoff / inventory and reporting gate','script_ids':['ES-M02-A01-S-V03-GATE','ES-M02-A01-S-V03-GATETEST','ES-M02-A01-S-V03-HANDOFF','ES-M02-A01-S-DM01-AUDIT','ES-M02-A01-S-DM01-CATALOG-R1'],'action':'REUSE','output':'versioned manifests, checksum indexed outputs, future reuse gate','hold':'execution replay of entire tool not performed'}]
(pub/'WORKFLOW_STAGE_MAP_v0.8.0.json').write_text(json.dumps({'tool_id':'LIT-TOOL-ES-M02-001','workflow_id':'ES-M02-A01-W02','version':'0.8.0-frozen-diagnostic','prior_contract':'../ES-M02-A01_v0.3/tool/WORKFLOW_STAGE_MAP.json','stages':st,'instruction':'Do not rerun by default; match version/input/code/config/hash and validation. No new changes to frozen surface.'},indent=2))
s.update({'duplicate_GitHub_readback':len(dups),'recovered_intermediates':len(missing),'recovered_bytes':sum(int(x['bytes']) for x in missing),'current_Library_metadata_matches':len(receipt),'frozen_v080_outputs_bitwise_equal':len(frozen),'backlog_historical_scripts':len([r for r in reg if r['version']!='0.8.0']),'backlog_log_linked':len([r for r in runs if r['version']!='0.8.0']),'backlog_failed_traceback':len([r for r in runs if r['version']!='0.8.0' and r['evidence']=='failure_traceback']),'backlog_without_matching_log':len([r for r in reg if r['version']!='0.8.0' and not r['log_member']]),'distinct_script_hashes':len({r['sha256'] for r in reg})})
(pub/'SUMMARY.json').write_text(json.dumps(s,indent=2,ensure_ascii=False))
# Visual evidence based on actual inventory totals, no private geography.
fig,ax=plt.subplots(figsize=(10,3.7),layout='constrained')
labels=['In existing private archives','In GitHub (exact readback)','Recover only missing']
vals=[s['local_already_archived'],s['duplicate_GitHub_readback'],s['recovered_intermediates']]
bars=ax.barh(labels,vals,color=['#2f836e','#79afa4','#d69942']);ax.invert_yaxis();ax.set_xlim(0,max(vals)*1.17);ax.bar_label(bars,padding=4);ax.set_xlabel('Local scoped files');ax.spines[['top','right','left']].set_visible(False);ax.set_title('DM01 preservation decision — 339 files, no scientific recalculation')
fig.savefig(pub/'inventory_disposition.svg');plt.close(fig)
fig,ax=plt.subplots(figsize=(10,3.6),layout='constrained')
ax.axis('off')
from matplotlib.patches import FancyBboxPatch
from matplotlib.lines import Line2D
ax.set_xlim(0,10);ax.set_ylim(0,3.6)
boxes=[(.15,2.1,2.2,.95,'Existing capture\n& mosaic (T01–T04)'),(2.7,2.1,2.2,.95,'v0.6–v0.7.2\nOCR and road register'),(5.25,2.1,2.2,.95,'v0.7.3\nrelative alignment'),(7.8,2.1,2.04,.95,'v0.8.0\n10 m & parcel proxy')]
for x,y,w,h,t in boxes:
 ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.08',facecolor='#e5f2ec',edgecolor='#317865',linewidth=1.3));ax.text(x+w/2,y+h/2,t,ha='center',va='center',fontsize=10)
for a,b in zip(boxes[:-1],boxes[1:]):ax.annotate('',xy=(b[0]-.04,b[1]+b[3]/2),xytext=(a[0]+a[2]+.04,a[1]+a[3]/2),arrowprops={'arrowstyle':'->','color':'#317865','lw':1.5})
ax.text(5,.45,'REUSE only | frozen diagnostic outputs | production approval and Viewer remain HOLD',ha='center',va='center',fontsize=10,color='#345747')
ax.annotate('Official R8 grid + parcel source (reuse)',xy=(8.7,2.1),xytext=(6.4,1.15),ha='center',arrowprops={'arrowstyle':'->','color':'#6c7f87'},fontsize=9)
fig.savefig(pub/'frozen_workflow.svg');plt.close(fig)
# Reports (public aggregate and private index delta). No private source files or spatial imagery exposed.
md=f"""# ES-M02-A01 DM01 台帳整理・診断成果凍結 v1.0
2026-12-22 JST｜v0.8.0を凍結。ユーザー指示により追加の地価面・OCR・位置合わせ等の修正を行わない。

## 1. 実体照合
- v0.5〜v0.8.0の8 ZIP・8 HTML（16件）を既存Library回読実体とバイト比較し一致。Libraryの現行メタデータ16件も名称・サイズ一致。
- 8 ZIPの331メンバー全数を読み出してCRCとSHA-256を記録。実コード50件（全50ハッシュ異なる）・ログ37件のローカル/アーカイブバイト一致。
- v0.8.0の7コードは既に台帳登録済み。過去版43コードを追補登録対象とし、内30コードには対応ログがあり、5件の失敗Tracebackを含む。13コードは対応ログなし。ログの終了コード記録がないものは推定しない。空ログも明示。
- 339ローカルファイルのうち312は既存ZIP、12はGitHub同一内容、残15のみ補完保存の対象。42MB弱の旧中間GIS・比較資源・保存レシートを重複させずに回収する。v0.8.0成果23ファイルは旧manifestのSHA・サイズ一致。地理計算再実行0。

![ファイルの採否](inventory_disposition.svg)

## 2. 成果の再利用系列
![現在の再利用系列](frozen_workflow.svg)

| 版 | 記録された主成果 | 位置付け |
|---|---|---|
"""
for r in hr:md+=f"| {r['version']} | {r['output_aggregate']} | {r['decision']} |\n"
md+="""
## 3. 台帳と取得方法
- [版別系譜](VERSION_LINEAGE.csv) ・ [アーカイブ](ARCHIVE_REGISTER.csv) ・ [実コードメンバー索引](SCRIPT_MEMBER_REGISTER.csv) ・ [ログ索引](RUN_LOG_MEMBER_REGISTER.csv)
- [再利用工程マップ](WORKFLOW_STAGE_MAP_v0.8.0.json) ・ [集計](SUMMARY.json)
- コードの正本は既存の版付きZIP内メンバー。スクリプトID→アーカイブ名→メンバー名→SHAを照合して回収する。公開GitHubはコード索引・集計・契約、非公開Libraryは個別地理データ・図版・原始ログを管理する。コードの多重コピーや旧結果の再計算を行わない。
- 過去実行の設定は全対象版のZIPに保存されている。専用入力ハッシュmanifestのない版は設定と現在ファイル所在・現在SHAを回顧的に記録し、実行当時のSHA検証済みと取り違えない。
- 0.1〜0.4.1は既存台帳を参照。既存初期Viewer・原コード欠落・原点真値・本体Viewer未統合のHOLDは解消していない。

## 4. 凍結と未解決課題
ユーザーはv0.8.0成果を評価し、追加修正を止め台帳整理へ移る方針を示した。**診断成果の凍結であり、正式価格単位・測地系・絶対位置・距離閾値・実接道・再配布条件への承認ではない。** 16分類・同質景観ポリゴン個別集計・Viewer接続は残工程として保留する。旧バージョン・原本・新旧GISの削除/改変なし。将来の再開は凍結済み資産を優先し、依存変更時だけ別版で処理する。
"""
(pub/'TECHNICAL_REPORT_JA.md').write_text(md)
# Minimal Markdown conversion (tables, figures, links); intentionally no network images.
chunks=[];in_table=False
def fmt(t):
 t=escape(t);t=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'<a href="\2">\1</a>',t);return t.replace('**','')
for line in md.splitlines():
 if line.startswith('|'):
  if not in_table:chunks.append('<table>');in_table=True
  cells=[x.strip() for x in line.strip('|').split('|')]
  if all(x=='---' for x in cells):continue
  chunks.append('<tr>'+''.join('<td>'+fmt(x)+'</td>' for x in cells)+'</tr>');continue
 if in_table:chunks.append('</table>');in_table=False
 if line.startswith('# '):chunks.append('<h1>'+fmt(line[2:])+'</h1>')
 elif line.startswith('## '):chunks.append('<h2>'+fmt(line[3:])+'</h2>')
 elif line.startswith('!['):
  alt,fn=re.match(r'!\[([^]]+)\]\(([^)]+)\)',line).groups();raw=(pub/fn).read_bytes();enc=base64.b64encode(raw).decode();assert base64.b64decode(enc)==raw
  chunks.append('<figure><img alt="'+escape(alt)+'" src="data:image/svg+xml;base64,'+enc+'"><figcaption>'+escape(alt)+'</figcaption></figure>')
 elif line.strip():chunks.append('<p>'+fmt(line.removeprefix('- '))+'</p>')
if in_table:chunks.append('</table>')
html='<!DOCTYPE html><html lang="ja"><head><meta charset="utf-8"><title>DM01 ES-M02-A01 台帳整理</title><style>body{font:16px/1.75 system-ui,sans-serif;max-width:1000px;margin:35px auto;padding:0 20px;color:#22362f}h2{border-bottom:1px solid #cbdcd5}table{border-collapse:collapse;width:100%;font-size:14px}td{border-bottom:1px solid #d9e3df;padding:7px}td:first-child{white-space:nowrap}figure{margin:24px 0}img{max-width:100%;display:block}figcaption{color:#61756c;font-size:14px}</style></head><body>'+''.join(chunks)+'</body></html>'
(pub/'TECHNICAL_REPORT_JA.html').write_text(html)
# Statics links to same-directory artifacts and embedded figures; no browser executable.
for x in re.findall(r'href="([^"]+)"',html):assert (pub/x).is_file(),x
for n in ['inventory_disposition.svg','frozen_workflow.svg']:assert (pub/n).is_file()
print(json.dumps(s,indent=2,ensure_ascii=False))
