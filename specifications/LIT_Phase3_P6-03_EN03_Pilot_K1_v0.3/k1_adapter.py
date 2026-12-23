"""P6-03 K1 v0.3: compose existing DM02 and EN03 results without claiming crosswalks.
Read-only, no AI calls, no result promotion. Python 3.10+ standard library.
"""
from __future__ import annotations
from pathlib import Path
import hashlib

SCHEMA = 'lit.kg.en03-composed-packet.v0.3'

def _digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def compose(dialogue_context, en03_context, knowledge_db, indicator_csv, coefficient_csv,
            mesh_json, lookup, mission_packet, explanation=None):
    """Inject *existing* DM02 Pilot B and EN03 v0.2 functions; never replace either.

    A-D context has a selected 10m cell; EN03 context requests an indicator and year.
    Neither context entails a causal or functional link between the selected class and EN03.
    """
    if dialogue_context.get('schema') != 'lit.dialogue.context.v0.1' or dialogue_context.get('status') != 'selected':
        raise ValueError('Selected DM02 context required')
    if dialogue_context.get('site_id') != 'fujisawa' or en03_context.get('site_id') != 'fujisawa':
        raise ValueError('Site mismatch / unsupported site')
    if en03_context.get('indicator_id') != 'EN-03':
        raise ValueError('EN-03 indicator required')
    if en03_context.get('spatial_unit_id') not in (None, '', 'utm54n_10m_v01'):
        raise ValueError('No verified spatial crosswalk for the requested unit')
    before = _digest(knowledge_db)
    knowledge = lookup(dialogue_context, knowledge_db)
    after = _digest(knowledge_db)
    if before != after:
        raise RuntimeError('Knowledge DB modified')
    attrs = dialogue_context.get('selection', {}).get('attributes', {})
    ref = knowledge.get('selection_ref', {})
    if knowledge.get('status') != 'registry_lookup_only' or knowledge.get('schema') != 'lit.dialogue.knowledge-result.v0.1':
        raise ValueError('Unexpected Knowledge Core output')
    if ref.get('site_id') != 'fujisawa' or ref.get('z03') != attrs.get('Z03') or ref.get('grid') != dialogue_context.get('grid') or ref.get('classification_version') != dialogue_context.get('classification_version'):
        raise ValueError('Knowledge selection mismatch')
    if any(x.get('status') != 'unverified_candidate' for x in knowledge.get('candidate_links', [])):
        raise ValueError('Unapproved knowledge link was promoted')
    mission = mission_packet(indicator_csv, coefficient_csv, mesh_json, en03_context)
    if mission.get('schema') != 'lit.kg.coefficient-mission-packet.v0.2':
        raise ValueError('Unexpected mission packet')
    policy = mission.get('policy', {})
    if any(policy.get(x) is not False for x in ('formal_calculation_allowed','new_numeric_calculation_allowed','mesh_replacement_allowed','knowledge_write','ai_called')):
        raise ValueError('Mission safety policy mismatch')
    if mission.get('context', {}).get('site_id') != dialogue_context['site_id']:
        raise ValueError('Mission site mismatch')
    output = {
       'schema': SCHEMA,
       'selection': {'site_id': ref['site_id'], 'grid': ref.get('grid'), 'z03': ref.get('z03'), 'classification_version':ref.get('classification_version')},
       'classification': knowledge.get('classification', []),
       'knowledge_candidates': knowledge.get('candidate_links', []),
       'mission': mission,
       'cross_model_relation': {'status':'not_established', 'reason':'DM02 landscape candidate links are not ES EN-03 applicability claims'},
       'provenance': {'knowledge_db_sha256':before, 'knowledge_source':'DM02 Pilot B lookup', 'mission_source':'EN03 K1 v0.2 packet'},
       'human_review': {'status':'pending'},
       'knowledge_write':False,'ai_model_called':False
    }
    if explanation is not None:
        draft=explanation(dialogue_context,knowledge,'この景観選択とEN-03の関係を説明して')
        if draft.get('knowledge_write') is not False or draft.get('ai_model_called') is not False or draft.get('interpretation', {}).get('status') != 'not_established':
            raise ValueError('DM02 explanation safety not satisfied')
        output['dm02_explanation']=draft
    return output
