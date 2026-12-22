"""DM02 Pilot D: synthetic vertical contract test, Phase2 Knowledge -> Pilot B -> C.
Existing Pilot A context payload is simulated, not JavaScript execution.
Use --db/--context-json for a separate actual-asset integration check.
"""
import argparse, hashlib, json, sqlite3, sys, tempfile
from pathlib import Path
PARENT = Path(__file__).resolve().parent.parent
sys.path.insert(0,str(PARENT / "pilot_knowledge_v0.1"))
sys.path.insert(0,str(PARENT / "pilot_explanation_v0.1"))
from knowledge_lookup import lookup
from explanation_packet import prepare_packet

CONTEXT={"schema":"lit.dialogue.context.v0.1","status":"selected","site_id":"fujisawa",
 "grid":{"row":20,"col":30,"grid_id":"utm54n_10m_v01"},
 "classification_version":"LIT_fujisawa_2017_v01",
 "selection":{"attributes":{"classification_valid":1,"Major5":3,"Small10":2,"Fine15":22,"Z01":14205,"Z03":13}}}

def fixture(path):
    with sqlite3.connect(path) as db:
        db.executescript("""
        CREATE TABLE class_dictionary(level TEXT,class_id INTEGER,parent_level TEXT,parent_id INTEGER,label TEXT,classification_version TEXT,legend_version TEXT);
        CREATE TABLE indicator_dictionary(metric_index INTEGER,metric_id TEXT,family TEXT,label TEXT,unit TEXT,reference_period TEXT,source_definition_status TEXT,execution_status TEXT);
        CREATE TABLE class_indicator_candidate(level TEXT,class_id INTEGER,metric_id TEXT,status TEXT);
        CREATE TABLE source_document(filename TEXT);
        INSERT INTO class_dictionary VALUES('major',3,NULL,NULL,'畑作系景観','LIT_fujisawa_2017_v01','C12_legend_v01');
        INSERT INTO class_dictionary VALUES('small',2,'major',3,'平坦畑作・道路混在','LIT_fujisawa_2017_v01','C12_legend_v01');
        INSERT INTO class_dictionary VALUES('fine',22,'small',2,'施設・道路混在型畑作','LIT_fujisawa_2017_v01','C12_legend_v01');
        INSERT INTO indicator_dictionary VALUES(0,'B2','Spectral','Sentinel-2 B2','反射率','2017','documented','not_enabled_pending_value_audit');
        INSERT INTO class_indicator_candidate VALUES('fine',22,'B2','unverified_candidate');
        INSERT INTO source_document VALUES('LIT-P1-04a_Metric_Registry_v02.json');
        """)

def check(context,dbpath):
    before=hashlib.sha256(Path(dbpath).read_bytes()).hexdigest()
    knowledge=lookup(context,dbpath,max_indicators=8)
    packet=prepare_packet(context,knowledge,"この景観型は施設農業であると判断できるか")
    after=hashlib.sha256(Path(dbpath).read_bytes()).hexdigest()
    assert before==after, "Knowledge DB changed"
    assert packet["interpretation"]["status"]=="not_established"
    assert knowledge["candidate_links"][0]["status"]=="unverified_candidate"
    assert packet["human_review"]["status"]=="pending"
    assert packet["knowledge_write"] is False and packet["ai_model_called"] is False
    mismatch={**context,"selection":{"attributes":{**context["selection"]["attributes"],"Z03":12}}}
    try: prepare_packet(mismatch,knowledge,"check")
    except ValueError: pass
    else: raise AssertionError("Mismatched Z03 should fail")
    return {"status":"PASS","class_id":packet["registered_classification"]["fine_id"],
            "class_label":packet["registered_classification"]["fine_label"],
            "explanation":packet["interpretation"]["status"],
            "candidate":knowledge["candidate_links"][0]["status"],
            "db_sha256_unchanged":True,"ai_called":False,"knowledge_write":False}

if __name__=="__main__":
    ap=argparse.ArgumentParser()
    ap.add_argument("--db",help="Existing SQLite path (read only)")
    ap.add_argument("--context-json",help="Pilot A JSON for actual viewer context")
    a=ap.parse_args()
    ctx=json.loads(Path(a.context_json).read_text()) if a.context_json else CONTEXT
    if a.db:
        result=check(ctx,Path(a.db))
        result["test_scope"]="actual_sqlite_dictionary_only_no_viewer_or_ai"
    else:
        with tempfile.TemporaryDirectory() as t:
            db=Path(t)/"synthetic.sqlite";fixture(db)
            result=check(ctx,db)
            result["test_scope"]="synthetic_context_and_sqlite_fixture"
    print(json.dumps(result,ensure_ascii=False,indent=2))
