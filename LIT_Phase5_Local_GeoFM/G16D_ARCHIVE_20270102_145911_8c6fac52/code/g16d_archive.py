#!/usr/bin/env python3
"""Archive G16D aggregate QA without rerunning model or leaking private tensors."""
import csv,datetime,hashlib,html,json,os,sys,zipfile
from pathlib import Path

def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(p.read_text())
def save(p,x):p.write_text(json.dumps(x,indent=2,ensure_ascii=False)+'\n')
def demand(ok,msg):
    if not ok:raise RuntimeError(msg)

def main():
    os.umask(0o077)
    base=Path.home()/'LIT/LIT_Phase5_G16_Runs'
    src=base/'G16C_20270102_143329_cd6c9900/restricted/G16D_derived_product_tile_v01'
    inp,inf,csvfile=[src/n for n in ('MODEL_INPUT_QA.json','INFERENCE_RESULT.json','TILE_OVERLAP_QA.csv')]
    for p in (inp,inf,csvfile,src/'PRIVATE_INPUT_TILES.npz',src/'PRIVATE_TILE_EMBEDDINGS.npz'):
        demand(p.is_file() and not p.is_symlink(),'SOURCE_NOT_ACCESSIBLE: '+str(p))
    i,j=read(inp),read(inf)
    demand(i['status']=='MODEL_INPUT_PASS' and j['status']=='TILE_OVERLAP_PASS' and j['all_pass'],'NO_VALIDATED_PASS')
    demand(i['union_centers']==96 and i['overlap_centers']==32 and j['overlap_cells']==32 and j['contexts']==3,'SCOPE_MISMATCH')
    demand(i['private_input_sha256']==sha(src/'PRIVATE_INPUT_TILES.npz'),'INPUT_SHA_MISMATCH')
    demand(i['arm']==j['arm']=='TWO_GROUP_SIMULTANEOUS' and i['fold']==j['fold']=='Q1','MODEL_MISMATCH')
    demand(i['new_optimizer_updates']==j['new_optimizer_updates']==0 and j['device']=='mps','RUNTIME_MISMATCH')
    with csvfile.open(newline='') as f:rows=list(csv.DictReader(f))
    contexts={'VISIBLE_NEIGHBOR','TARGET_HIDDEN_GEO_CONTEXT','NO_CONTEXT_BLIND_CONTROL'}
    demand(len(rows)==6 and {r['context'] for r in rows}==contexts and {r['comparison'] for r in rows}=={'A_vs_B','A_vs_UNION'},'QA_ROWS_MISMATCH')
    for r in rows:
        demand(r['pass_result'].lower()=='true' and int(r['overlap_centers'])==32 and float(r['max_cosine_distance'])<=1e-6+1e-14,'QA_ROW_HOLD')
    source_sha={p.name:sha(p) for p in (inp,inf,csvfile,src/'PRIVATE_INPUT_TILES.npz',src/'PRIVATE_TILE_EMBEDDINGS.npz')}
    rid='G16D_ARCHIVE_'+datetime.datetime.now().strftime('%Y%m%d_%H%M%S')+'_'+source_sha['INFERENCE_RESULT.json'][:8]
    dest=base/rid
    demand(not dest.exists(),'RUN_ALREADY_EXISTS')
    safe=dest/'safe';safe.mkdir(parents=True,mode=0o700)
    with (safe/'G16D_OVERLAP_AGGREGATES.csv').open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=['context','comparison','overlap_centers','max_component_abs','max_cosine_distance','pass_result'])
        writer.writeheader();writer.writerows(rows)
    svg='''<svg xmlns="http://www.w3.org/2000/svg" width="680" height="215" viewBox="0 0 680 215"><rect width="680" height="215" fill="#f8fafc"/><rect x="35" y="35" width="230" height="125" fill="#9dc1e4" fill-opacity=".7" stroke="#3677b5" stroke-width="2"/><rect x="150" y="35" width="230" height="125" fill="#8fd0ad" fill-opacity=".6" stroke="#35895c" stroke-width="2"/><rect x="150" y="35" width="115" height="125" fill="#638fb5" fill-opacity=".6"/><g font-size="16" fill="#20334a" font-family="sans-serif"><text x="50" y="190">A: 64 cells</text><text x="275" y="190">B: 64 cells</text><text x="186" y="103" font-weight="bold">32</text><text x="425" y="75">Union: 96 cells</text><text x="425" y="105">64D × 3 contexts</text><text x="425" y="140">Overlap: PASS</text></g></svg>'''
    (safe/'G16D_TILE_OVERLAP.svg').write_text(svg)
    lines=['| 条件 | 比較 | 最大成分絶対差 | 最大cosine距離 |','|---|---|---:|---:|']
    for r in rows:lines.append('| '+ ' | '.join(r[k] for k in ('context','comparison','max_component_abs','max_cosine_distance'))+' |')
    md='\n'.join(['# G16D 小規模10mタイル推論技術報告','','**MODEL_INPUT_PASS / TILE_OVERLAP_PASS**。既存C11派生分光・G7地物・G12 Q1二群同時投入モデルを使用。96中心、2タイル各64中心、重複32中心。追加学習0回。','','## 64D埋め込みの重複一致（実測）','',*lines,'','各成分許容差 atol=3e-5、rtol=2e-5、cosine距離<=1e-6。3条件×2比較。','','## 科学的・来歴上の制約','','C11の10m派生製品を既存検証の範囲で再利用。ネイティブ20mバンドの元画素別寄与は再構成していない（本技術試験では非停止）。G14の独立境界はなく、景観分類精度はNOT_TESTED。全域推論は未実施。','','原座標・64D個別配列・重みはMac restrictedに残す。GitHub/Drive保存検収は別ゲート。','','## 系譜','','- Checkpoint SHA256: '+i['checkpoint_sha256'],'- Input QA SHA256: '+source_sha['MODEL_INPUT_QA.json'],'- Inference result SHA256: '+source_sha['INFERENCE_RESULT.json'],'- Original QA CSV SHA256: '+source_sha['TILE_OVERLAP_QA.csv'],'- [C11 technical report](https://github.com/wyan60/note/blob/main/C_series_geofm_japan/C11_C12_shared_data/spectral/C11_Spectral2017_technical_report.md)','',''])
    (safe/'G16D_REPORT_JA.md').write_text(md)
    trs=''.join('<tr>'+''.join('<td>'+html.escape(r[k])+'</td>' for k in ('context','comparison','max_component_abs','max_cosine_distance'))+'</tr>' for r in rows)
    page='<!doctype html><html lang="ja"><head><meta charset="utf-8"><style>body{font:15px/1.65 sans-serif;max-width:900px;margin:3rem auto;color:#25364b}table{border-collapse:collapse;width:100%;font-size:12px}th,td{border:1px solid #ccd5df;padding:8px}th{background:#edf4fa}</style></head><body><h1>G16D 小規模10mタイル検証</h1><h2>MODEL_INPUT_PASS / TILE_OVERLAP_PASS</h2><p>96中心、重複32セル、64D×3条件。新規学習0回。科学的景観分類精度 NOT_TESTED。</p>'+svg+'<table><tr><th>条件</th><th>比較</th><th>最大成分絶対差</th><th>最大cosine距離</th></tr>'+trs+'</table><p>20m S2ネイティブ画素寄与は未再構成。C11の既存派生10m製品の技術的数値整合性のみ検証。原データ・個別埋め込みはMac閉域。</p></body></html>'
    (safe/'G16D_REPORT_JA.html').write_text(page)
    pdf='MISSING_REPORTLAB'
    try:
        from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle
        from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
        from reportlab.lib import colors
        from reportlab.pdfbase import pdfmetrics
        from reportlab.pdfbase.cidfonts import UnicodeCIDFont
        pdfmetrics.registerFont(UnicodeCIDFont('HeiseiKakuGo-W5'))
        styles=getSampleStyleSheet();styles.add(ParagraphStyle(name='JP',fontName='HeiseiKakuGo-W5',fontSize=10,leading=16))
        doc=SimpleDocTemplate(str(safe/'G16D_REPORT_JA.pdf'))
        story=[Paragraph('G16D 小規模10mタイル技術検収',styles['JP']),Spacer(1,12),Paragraph('MODEL_INPUT_PASS / TILE_OVERLAP_PASS',styles['JP']),Spacer(1,12)]
        tab=Table([['Context','Comparison','Max absolute','Max cosine']]+[[r[k] for k in ('context','comparison','max_component_abs','max_cosine_distance')] for r in rows],colWidths=[170,110,110,100]);tab.setStyle(TableStyle([('FONTSIZE',(0,0),(-1,-1),7),('GRID',(0,0),(-1,-1),.25,colors.grey)]));story.append(tab)
        story += [Spacer(1,18),Paragraph('96中心、重複32セル。新規学習0回。景観分類精度未検証。',styles['JP'])]
        doc.build(story);pdf='GENERATED_VISUAL_NOT_VERIFIED'
    except ImportError:pass
    manifest={'run_id':rid,'technical_status':'TILE_OVERLAP_PASS','archive_status':'LOCAL_ONLY_REMOTE_NOT_VERIFIED','pdf_status':pdf,'source_private_hashes':source_sha,'n_overlap':32,'n_union':96,'comparison_rows':6,'new_optimizer_updates':0,'scientific_landscape_accuracy':'NOT_TESTED'}
    save(safe/'G16D_ARCHIVE_MANIFEST.json',manifest)
    sums=[sha(p)+'  '+p.name for p in sorted(safe.iterdir()) if p.name!='SHA256SUMS.txt'];(safe/'SHA256SUMS.txt').write_text('\n'.join(sums)+'\n')
    z=dest/(rid+'_PUBLIC.zip')
    with zipfile.ZipFile(z,'x',compression=zipfile.ZIP_DEFLATED) as out:
        for p in sorted(safe.iterdir()):out.write(p,p.name)
    with zipfile.ZipFile(z) as test:demand(test.testzip() is None,'ZIP_CRC_FAIL')
    (dest/(z.name+'.sha256')).write_text(sha(z)+'  '+z.name+'\n')
    print('G16D_LOCAL_ARCHIVE_PASS\nRUN:',rid,'\nZIP:',z,'\nPDF:',pdf,'\nREMOTE: NOT_DONE')
if __name__=='__main__':
    try:main()
    except Exception as e:print('G16D_ARCHIVE_HOLD:',e,file=sys.stderr);sys.exit(2)
