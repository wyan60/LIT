"""In-memory fixture written to a temporary DB; never touches actual LIT DB."""
import sqlite3
import tempfile
import unittest
from pathlib import Path
from knowledge_lookup import lookup

CTX = {"schema":"lit.dialogue.context.v0.1","status":"selected","site_id":"fujisawa",
       "grid":{"row":10,"col":11,"grid_id":"utm54n_10m_v01"},
       "classification_version":"LIT_fujisawa_2017_v01",
       "selection":{"attributes":{"classification_valid":1,"Major5":3,
                                  "Small10":2,"Fine15":22,"Z03":13}}}

class KnowledgeLookupTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = Path(self.tmp.name)/"fixture.sqlite"
        with sqlite3.connect(self.db) as c:
            c.executescript("""
            CREATE TABLE class_dictionary(level TEXT,class_id INTEGER,parent_level TEXT,parent_id INTEGER,label TEXT,classification_version TEXT,legend_version TEXT);
            CREATE TABLE indicator_dictionary(metric_index INTEGER,metric_id TEXT,family TEXT,label TEXT,unit TEXT,reference_period TEXT,source_definition_status TEXT,execution_status TEXT);
            CREATE TABLE class_indicator_candidate(level TEXT,class_id INTEGER,metric_id TEXT,status TEXT);
            CREATE TABLE source_document(filename TEXT);
            INSERT INTO class_dictionary VALUES('major',3,NULL,NULL,'畑作系景観','v01','legend');
            INSERT INTO class_dictionary VALUES('small',2,'major',3,'平坦畑作・道路混在','v01','legend');
            INSERT INTO class_dictionary VALUES('fine',22,'small',2,'施設・道路混在型畑作','v01','legend');
            INSERT INTO indicator_dictionary VALUES(1,'Slope','Terrain','傾斜','degree','2017','documented','not_enabled');
            INSERT INTO class_indicator_candidate VALUES('fine',22,'Slope','unverified_candidate');
            INSERT INTO source_document VALUES('original.json');
            """)
    def tearDown(self): self.tmp.cleanup()

    def test_lookup_readonly_and_candidate_not_promoted(self):
        r=lookup(CTX,self.db)
        self.assertEqual(len(r["classification"]),3)
        self.assertEqual(r["classification"][2]["class_id"],22)
        self.assertEqual(r["candidate_links"][0]["status"],"unverified_candidate")
        self.assertFalse(r["persist"])
        self.assertEqual(r["source_document_count"],1)

    def test_invalid_context_fails(self):
        bad={**CTX, "status":"classification_invalid"}
        with self.assertRaises(ValueError): lookup(bad,self.db)
        with self.assertRaises(ValueError): lookup(CTX,self.db,max_indicators=100)
        with self.assertRaises(ValueError): lookup({**CTX,"site_id":"elsewhere"},self.db)

    def test_missing_class_fails(self):
        a=dict(CTX["selection"]["attributes"]);a["Fine15"]=999
        with self.assertRaises(ValueError):
            lookup({**CTX,"selection":{"attributes":a}},self.db)

if __name__=="__main__": unittest.main()
