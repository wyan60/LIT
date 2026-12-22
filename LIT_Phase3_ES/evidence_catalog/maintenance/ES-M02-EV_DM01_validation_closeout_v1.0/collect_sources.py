from pathlib import Path
import json,hashlib,zipfile,io,csv
import pandas as pd
D=Path(__file__).resolve().parent;R=D.parent;P=D/'private';U=D/'public';C=json.loads((D/'config.json').read_text())
def sha(b):return hashlib.sha256(b).hexdigest()
checks=[]; manifest=[]; stages=[]; knows=[]; private_knowledge=[]; figs=[]
def ck(b,msg):assert b,msg;checks.append(msg)
expected={'EV01':(92,0,8,5),'EV02':(85,8,9,8),'EV03':(393,0,7,7),'EV03A':(47,0,4,5)}
commits={'EV01':'eaca6538d04930b3ba8bd0060236162c166b71d4','EV02':'4b3355f97d3ab55af10fb5787d32ab7b454adae5','EV03':'e8f2a907ffc25a0835f2314989a36f7e40ccafad','EV03A':'c57cb139cc55d0dced3383e408b278564c8df3b3'}
for key,folder in C['inputs'].items():
 B=R/folder; m=json.loads((B/'public/RUN_MANIFEST.json').read_text())
 zname=next(name for name in m['private_artifacts'] if name.endswith('.zip'));hname=next(name for name in m['private_artifacts'] if name.endswith('.html'))
 zpath=B/'delivery'/zname; hpath=B/'delivery'/hname
 for name,path in [(zname,zpath),(hname,hpath)]:
  ck(sha(path.read_bytes())==m['private_artifacts'][name]['sha256'],key+' '+name+' registered SHA')
 n,g,k,nf=expected[key]
 ck(m['validation']['check_count']==n,key+' prior check count')
 if g:ck(len(m['validation']['GIS_QA_checks'])==g,key+' prior GIS checks')
 with zipfile.ZipFile(zpath) as z:
  ck(z.testzip() is None,key+' archive CRC')
  names=z.namelist()
  def exact(member,local=None):
   b=z.read(member)
   if local is not None:ck(b==local.read_bytes(),key+' source exact '+member)
   manifest.append({'stage':key,'archive':zname,'archive_sha256':m['private_artifacts'][zname]['sha256'],'member':member,'member_sha256':sha(b),'bytes':len(b)})
   return b
  prefix='' if key=='EV01' else 'private/'
  md=exact(prefix+'TECHNICAL_REPORT_JA.md',B/'private/TECHNICAL_REPORT_JA.md')
  st=P/'source_reports'/key;st.mkdir(exist_ok=True)
  # Registered originals copied with original relative figure paths, for offline reading. Main report embeds them without duplication.
  (st/'TECHNICAL_REPORT_JA.md').write_bytes(md)
  public_bytes=exact('public/KNOWLEDGE_CANDIDATES.csv',B/'public/KNOWLEDGE_CANDIDATES.csv')
  pub=pd.read_csv(io.BytesIO(public_bytes));ck(len(pub)==k,key+' knowledge count')
  for record in pub.to_dict('records'):
   knows.append({'stage':key,'finding_id':record.get('finding_id',record.get('id')),'theme':record.get('theme',record.get('knowledge_candidate')),'limitation':record.get('interpretation_limit',record.get('limits',record.get('limitation'))),'next_independent_check':record.get('next_verification',record.get('next_independent_check','')),'status':'DIAGNOSTIC_NOT_SCIENTIFIC_APPROVAL','source_commit':commits[key]})
  if key!='EV03A':
   b=exact(prefix+'KNOWLEDGE_FINDINGS_PRIVATE.csv',B/'private/KNOWLEDGE_FINDINGS_PRIVATE.csv')
   (st/'KNOWLEDGE_FINDINGS_PRIVATE.csv').write_bytes(b)
   for r in pd.read_csv(io.BytesIO(b)).to_dict('records'):
    private_knowledge.append({'stage':key,'finding_id':r.get('finding_id',r.get('id')),'theme':r.get('theme',r.get('knowledge_candidate')),'evidence':r.get('observed_diagnostic',r.get('diagnostic_observation',r.get('private_evidence',''))),'limitations':r.get('interpretation_limit',r.get('limits',r.get('limitation'))),'next_independent_check':r.get('next_verification',r.get('next_independent_check',''))})
  else:
   for r in pub.to_dict('records'):private_knowledge.append({'stage':key,'finding_id':r['id'],'theme':r['knowledge_candidate'],'evidence':'EV03A source report and agricultural context/association tables; human interpretation in HUMAN_DECISIONS.csv','limitations':r['limitation'],'next_independent_check':''})
  figure_members=[s for s in names if s.startswith(prefix+'figures/') and s.endswith(('.png','.svg')) and s.count('/')==prefix.count('/')+1]
  ck(len(figure_members)==nf,key+' figure count')
  for name in sorted(figure_members):
   f=Path(name).name
   b=exact(name,B/'private/figures'/f)
   target=st/'figures'/f;target.parent.mkdir(exist_ok=True);target.write_bytes(b)
   figs.append({'stage':key,'path':str(target.relative_to(P)),'source_member':name,'sha256':sha(b),'bytes':len(b)})
  stages.append({'stage':key,'version':'0.1','source_commit':commits[key],'archive':zname,'archive_sha256':m['private_artifacts'][zname]['sha256'],'standalone_html':hname,'html_sha256':m['private_artifacts'][hname]['sha256'],'mechanical_checks':n,'additional_GIS_checks':g,'knowledge_candidates':k,'figure_count':nf,'scientific_approval':'NOT_APPROVED','independent_reference':'NOT_PERFORMED','actual_browser':'NOT_VERIFIED'})
  # Include exact validated stage manifest as provenance, no private numbers added.
  (st/'RUN_MANIFEST.json').write_bytes((B/'public/RUN_MANIFEST.json').read_bytes())
for r in stages:
 b=R/C['inputs'][r['stage']]/'delivery'/r['archive']
 ck(sha(b.read_bytes())==r['archive_sha256'],r['stage']+' original archive unchanged')
ck(len(knows)==28 and len({r['finding_id'] for r in knows})==28,'28 unique original knowledge candidates')
ck(len(figs)==25,'25 source figures copied')
pd.DataFrame(stages).to_csv(U/'STAGE_INDEX.csv',index=False);pd.DataFrame(knows).to_csv(U/'KNOWLEDGE_CANDIDATES.csv',index=False)
pd.DataFrame(private_knowledge).to_csv(P/'KNOWLEDGE_EVIDENCE_PRIVATE.csv',index=False)
pd.DataFrame(figs).to_csv(P/'FIGURE_INDEX_PRIVATE.csv',index=False)
(U/'INPUT_MANIFEST.json').write_text(json.dumps({'base_commit':C['base_commit'],'inputs':manifest},indent=2,ensure_ascii=False))
(U/'VALIDATION.json').write_text(json.dumps({'checks':checks,'check_count':len(checks),'prior_mechanical_checks':sum(x['mechanical_checks'] for x in stages),'prior_GIS_checks':sum(x['additional_GIS_checks'] for x in stages),'stages':4,'knowledge_candidates':len(knows),'source_figures':len(figs),'no_calculation':True,'EV04_not_started':True,'scientific_acceptance':False},indent=2))
print('PASS',len(checks),'source verification checks; 4 stages; 28 original knowledge candidates; 25 frozen figures; 617 prior checks + 8 GIS checks (sum, not independent)')
