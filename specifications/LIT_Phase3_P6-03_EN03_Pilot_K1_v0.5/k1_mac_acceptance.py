#!/usr/bin/env python3
"""K1 v0.5: read-only acceptance on existing Mac Knowledge DB and ES registries."""
import argparse,hashlib,importlib.util,json
from pathlib import Path
EXPECTED_DB_SHA="6cb1ad4748c297e3138fe3c6a5ffda6acd9227c6bb01192781571aafa11404fd"
DB_DEFAULT="~/LIT_Environment_Backup/ENV-07c5_20261217_204548_8Dr0i2/lit_fujisawa_knowledge.sqlite"
FILES={
 "knowledge":"LIT_Master_Catalog/DM02_AI_Dialogue_Minimal_v0.1/pilot_knowledge_v0.1/knowledge_lookup.py",
 "explanation":"LIT_Master_Catalog/DM02_AI_Dialogue_Minimal_v0.1/pilot_explanation_v0.1/explanation_packet.py",
 "mission":"specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.2/en03_mission_packet.py",
 "adapter":"specifications/LIT_Phase3_P6-03_EN03_Pilot_K1_v0.3/k1_adapter.py",
 "indicator":"LIT_Phase3_ES/evidence_catalog/catalog/INDICATOR_CATALOG.csv",
 "coefficient":"LIT_Phase3_ES/evidence_catalog/catalog/COEFFICIENT_VALUE_REGISTER_BASELINE.csv",
 "mesh":"LIT_Phase3_ES/evidence_catalog/maintenance/ES-M02-EV01_landscape_profiles_v0.1/EN03_125M_REVISION_CANDIDATE.json"
}
def digest(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def module(path,name):
 spec=importlib.util.spec_from_file_location(name,path)
 mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 return mod
def run(root,db,context_file,expected_db_sha,strict=True):
 root=Path(root).expanduser().resolve();db=Path(db).expanduser().resolve()
 paths={key:root/rel for key,rel in FILES.items()}
 missing=[str(p) for p in [*paths.values(),db,Path(context_file)] if not p.is_file()]
 if missing:raise FileNotFoundError("Required existing files missing: "+repr(missing))
 before=digest(db)
 if strict and before!=expected_db_sha:
  raise ValueError("Knowledge DB SHA changed from registered reference; review before test: "+before)
 context=json.loads(Path(context_file).read_text(encoding="utf-8"))
 dc=context.get("dialogue_context");ec=context.get("en03_context")
 if not isinstance(dc,dict) or not isinstance(ec,dict):raise ValueError("Both context objects required")
 if dc.get("site_id")!="fujisawa" or ec.get("site_id")!="fujisawa":raise ValueError("Site scope differs")
 kb=module(paths["knowledge"],"existing_knowledge_lookup")
 ex=module(paths["explanation"],"existing_explanation_packet")
 mission=module(paths["mission"],"existing_en03_packet")
 adapter=module(paths["adapter"],"existing_k1_adapter")
 out=adapter.compose(dc,ec,db,paths["indicator"],paths["coefficient"],paths["mesh"],kb.lookup,mission.packet,ex.prepare_packet)
 after=digest(db)
 if before!=after:raise RuntimeError("Knowledge DB changed")
 if out["cross_model_relation"]["status"]!="not_established":raise ValueError("Unsupported cross-model claim")
 policy=out["mission"]["policy"]
 if any(policy.get(k) is not False for k in ("formal_calculation_allowed","mesh_replacement_allowed","knowledge_write","ai_called")):raise ValueError("Safety gate failed")
 return {"status":"PASS_READ_ONLY_CONTEXT","knowledge_db_sha256_before":before,"knowledge_db_sha256_after":after,"db_matches_historical_record":before==expected_db_sha,"context_kind":"user_supplied_selection","inputs_sha256":{k:digest(p) for k,p in paths.items()},"packet":out,"scientific_approval":False,"mac_live_test":True}
def main():
 ap=argparse.ArgumentParser()
 ap.add_argument("--repo",required=True,help="Local wyan60/LIT checkout root")
 ap.add_argument("--db",default=DB_DEFAULT)
 ap.add_argument("--context",required=True,help="Existing Viewer selection + EN03 request JSON")
 ap.add_argument("--expected-db-sha256",default=EXPECTED_DB_SHA)
 ap.add_argument("--allow-db-version-change",action="store_true",help="Record mismatch and continue without treating old SHA as acceptance")
 ap.add_argument("--output",help="New output JSON path, no overwrites")
 args=ap.parse_args()
 result=run(args.repo,args.db,args.context,args.expected_db_sha256,not args.allow_db_version_change)
 payload=json.dumps(result,ensure_ascii=False,indent=2)
 if args.output:
  path=Path(args.output).expanduser();path.parent.mkdir(parents=True,exist_ok=True)
  with path.open("x",encoding="utf-8") as fp:fp.write(payload+"\n")
 else:print(payload)
if __name__=="__main__":main()
