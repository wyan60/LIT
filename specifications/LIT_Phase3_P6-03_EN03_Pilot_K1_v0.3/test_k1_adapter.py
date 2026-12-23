import csv, hashlib, json, sqlite3, tempfile, unittest
from pathlib import Path
from k1_adapter import compose

SC = 'lit.dialogue.knowledge-result.v0.1'
MS = 'lit.kg.coefficient-mission-packet.v0.2'

class K1Integration(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        d=Path(self.tmp.name)
        self.db=d/'knowledge.sqlite';self.i=d/'indicator.csv';self.v=d/'coefficient.csv';self.m=d/'mesh.json'
        with sqlite3.connect(self.db) as con:
            con.execute('create table kv(k text)');con.execute('insert into kv values(?)',('fixture',))
        with self.i.open('w',newline='') as f:
            w=csv.writer(f);w.writerow(['item_id','coefficient_id']);w.writerow(['EN-03','EN-HOUSEHOLD'])
        self.v.write_text('value_id,coefficient_id\nVAL-TEST,EN-HOUSEHOLD\n')
        self.m.write_text(json.dumps({'status':'HOLD'}))
        self.dc={'schema':'lit.dialogue.context.v0.1','status':'selected','site_id':'fujisawa','grid':{'grid_id':'utm54n_10m_v01','row':20,'col':30},'classification_version':'V1','selection':{'attributes':{'Z03':13,'Fine15':22,'Major5':3,'Small10':2}}}
        self.ec={'site_id':'fujisawa','indicator_id':'EN-03','target_year':2015,'mode':'EXPLORATORY'}
        self.lk=lambda c,p: {'schema':SC,'status':'registry_lookup_only','selection_ref':{'site_id':c['site_id'],'grid':c['grid'],'classification_version':c['classification_version'],'z03':c['selection']['attributes']['Z03']},'classification':[{'level':'fine','class_id':22,'label':'fixture'}], 'candidate_links':[{'metric_id':'B2','status':'unverified_candidate'}]}
        self.mp=lambda i,v,m,c: {'schema':MS,'context':{'site_id':c['site_id']},'policy':{'formal_calculation_allowed':False,'new_numeric_calculation_allowed':False,'mesh_replacement_allowed':False,'knowledge_write':False,'ai_called':False},'coefficient':{'coefficient_id':'EN-HOUSEHOLD','value_id':'VAL-TEST'},'alternatives':[{'state':'HOLD_SOURCE_ONLY'}]}
    def run_compose(self,**kw):
        return compose(kw.get('dc',self.dc),kw.get('ec',self.ec),self.db,self.i,self.v,self.m,kw.get('lk',self.lk),kw.get('mp',self.mp),kw.get('ex'))
    def test_composition(self):
        res=self.run_compose();self.assertEqual(res['cross_model_relation']['status'],'not_established');self.assertEqual(res['knowledge_candidates'][0]['status'],'unverified_candidate')
    def test_db_unchanged(self):
        before=hashlib.sha256(self.db.read_bytes()).hexdigest();self.run_compose();self.assertEqual(before,hashlib.sha256(self.db.read_bytes()).hexdigest())
    def test_site_mismatch(self):
        with self.assertRaises(ValueError):self.run_compose(ec={**self.ec,'site_id':'elsewhere'})
    def test_crosswalk_missing(self):
        with self.assertRaises(ValueError):self.run_compose(ec={**self.ec,'spatial_unit_id':'125m'})
    def test_bad_indicator(self):
        with self.assertRaises(ValueError):self.run_compose(ec={**self.ec,'indicator_id':'EN-04'})
    def test_context_schema(self):
        with self.assertRaises(ValueError):self.run_compose(dc={**self.dc,'schema':'invalid'})
    def test_candidate_promotion_block(self):
        def changed(c,p):
            x=self.lk(c,p);x['candidate_links'][0]['status']='approved';return x
        with self.assertRaises(ValueError):self.run_compose(lk=changed)
    def test_mission_policy_block(self):
        def promoted(i,v,m,c):
            x=self.mp(i,v,m,c);x['policy']['formal_calculation_allowed']=True;return x
        with self.assertRaises(ValueError):self.run_compose(mp=promoted)
    def test_selected_z03_mismatch(self):
        def bad(c,p):
            x=self.lk(c,p);x['selection_ref']['z03']=12;return x
        with self.assertRaises(ValueError):self.run_compose(lk=bad)
    def test_explanation_safety(self):
        out=self.run_compose(ex=lambda c,k,q:{'knowledge_write':False,'ai_model_called':False,'interpretation':{'status':'not_established'}})
        self.assertIn('dm02_explanation',out)
    def test_explanation_promotion_block(self):
        with self.assertRaises(ValueError):self.run_compose(ex=lambda c,k,q:{'knowledge_write':True,'ai_model_called':False,'interpretation':{'status':'approved'}})

if __name__=='__main__': unittest.main(verbosity=2)
