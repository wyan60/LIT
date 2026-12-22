import unittest
from explanation_packet import prepare_packet

C = {"schema":"lit.dialogue.context.v0.1","status":"selected","site_id":"fujisawa",
     "grid":{"row":10,"col":11,"grid_id":"utm54n_10m_v01"},
     "classification_version":"LIT_fujisawa_2017_v01",
     "selection":{"attributes":{"classification_valid":1,"Major5":3,"Small10":2,"Fine15":22,"Z03":13}}}
K = {"schema":"lit.dialogue.knowledge-result.v0.1","status":"registry_lookup_only",
     "selection_ref":{"site_id":"fujisawa","grid":C["grid"],"classification_version":"LIT_fujisawa_2017_v01","z03":13},
     "classification":[{"level":"major","class_id":3,"label":"畑作系景観"},
                       {"level":"small","class_id":2,"label":"平坦畑作・道路混在"},
                       {"level":"fine","class_id":22,"label":"施設・道路混在型畑作"}],
     "candidate_links":[{"metric_id":"Slope","status":"unverified_candidate"}]}

class TestPacket(unittest.TestCase):
    def test_no_evidence_no_causal_claim(self):
        packet = prepare_packet(C,K,"この景観の意味は？")
        self.assertEqual(packet["interpretation"]["status"],"not_established")
        self.assertIn("確定できません", packet["interpretation"]["statement"])
        self.assertFalse(packet["knowledge_write"])
        self.assertFalse(packet["ai_model_called"])
        self.assertEqual(packet["human_review"]["status"],"pending")
    def test_explicit_evidence(self):
        packet = prepare_packet(C,K,"これは温室？",[{"evidence_id":"E01","source_ref":"H27/audit","status":"candidate","statement":"施設候補が近傍に存在"}])
        self.assertEqual(packet["evidence_refs"],["E01"])
        self.assertEqual(packet["interpretation"]["status"],"not_established")
    def test_context_mismatch_rejected(self):
        k={**K,"selection_ref":{**K["selection_ref"],"z03":12}}
        with self.assertRaises(ValueError): prepare_packet(C,k,"なぜ？")
    def test_unsupported_approval_rejected(self):
        k={**K,"candidate_links":[{"metric_id":"Slope","status":"approved"}]}
        with self.assertRaises(ValueError): prepare_packet(C,k,"なぜ？")
    def test_missing_provenance_rejected(self):
        with self.assertRaises(ValueError): prepare_packet(C,K,"なぜ？",[{"evidence_id":"E1","status":"verified","statement":"a"}])

if __name__ == "__main__": unittest.main()
