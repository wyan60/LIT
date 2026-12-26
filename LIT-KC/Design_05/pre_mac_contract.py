#!/usr/bin/env python3
"""LIT-KC Design_05: pre-Mac contract validator. Synthetic/read-only plan ONLY.
This module neither opens the formal SQLite nor writes any LIT DB.
"""
from dataclasses import dataclass
from collections import defaultdict, deque
from hashlib import sha256
import json

ALLOWED_SOURCES = {'OWNER','EXTERNAL','SYSTEM'}

@dataclass(frozen=True)
class Asset:
    ref: str
    version: str
    digest: str
    grid: str
    time_basis: str

@dataclass(frozen=True)
class Formula:
    ref: str
    version: str
    target: str
    inputs: tuple
    unit: str
    denominator: str
    status: str
    scope: tuple

class ContractError(ValueError): pass

def check_bridge(bridge, known):
    # A documented mapping is NOT equivalent to live verification.
    if bridge['evidence_status'] != 'LIVE_VERIFIED':
        raise ContractError('BRIDGE_NOT_LIVE_VERIFIED')
    if bridge['external_key'] not in known.get(bridge['external_registry'], set()):
        raise ContractError('BRIDGE_EXTERNAL_KEY_MISSING')
    return True

def topological_order(nodes, edges):
    indeg={n:0 for n in nodes}; outgoing=defaultdict(set)
    for parent,child in edges:
        if parent not in indeg or child not in indeg: raise ContractError('UNKNOWN_DEPENDENCY_NODE')
        if child not in outgoing[parent]:
            outgoing[parent].add(child); indeg[child]+=1
    q=deque(sorted(n for n,v in indeg.items() if v==0)); order=[]
    while q:
        n=q.popleft();order.append(n)
        for x in sorted(outgoing[n]):
            indeg[x]-=1
            if indeg[x]==0:q.append(x)
    if len(order)!=len(nodes): raise ContractError('CYCLIC_CALCULATION_GRAPH')
    return order

def choose_formula(formulas, indicator, klass, unit, denominator):
    matches=[f for f in formulas if (indicator,klass) in f.scope and f.unit==unit and f.denominator==denominator and f.status=='ADOPTED']
    if len(matches)!=1: raise ContractError('NO_UNIQUE_APPROVED_FORMULA')
    return matches[0]

def plan(event, assets, formulas, dependencies, impacted_cells):
    if event['source_kind'] not in ALLOWED_SOURCES:raise ContractError('INVALID_TRIGGER_SOURCE')
    if event['source_kind']=='EXTERNAL' and not event.get('revision_verified',False):
        return {'status':'HOLD','reason':'UNVERIFIED_EXTERNAL_REVISION','recompute':[]}
    if event.get('change_class') in ('METADATA_ONLY','UNCHANGED'):
        return {'status':'REUSE','reason':'NON_NUMERIC_CHANGE','recompute':[]}
    topological_order(set(formulas),dependencies)
    if event.get('full_scope_requested') and not event.get('full_scope_approved'):
        return {'status':'HOLD','reason':'UNAUTHORIZED_FULL_RECALC','recompute':[]}
    if event.get('change_kind')=='AGGREGATION_GEOMETRY_CHANGED' and not event.get('mask_changed'):
        return {'status':'REAGGREGATE','reason':'CELL_VALUES_REUSED','recompute':['aggregation'], 'cells':sorted(impacted_cells)}
    changed=set(event.get('changed_models',[])); edges=defaultdict(set)
    for p,c in dependencies:edges[p].add(c)
    queue=list(changed);affected=set(changed)
    for n in queue:
        for successor in edges[n]:
            if successor not in affected:
                affected.add(successor);queue.append(successor)
    if not affected:return {'status':'REUSE','reason':'NO_AFFECTED_FORMULA','recompute':[]}
    if not impacted_cells:return {'status':'HOLD','reason':'UNKNOWN_SPATIAL_FOOTPRINT','recompute':[]}
    return {'status':'DIAGNOSTIC_PLAN','reason':'LIMITED_DEPENDENCIES','recompute':sorted(affected),'cells':sorted(impacted_cells)}

def authorize_formal(decision, request, bridges_verified):
    if request['execution_mode']!='FORMAL':return False
    return bool(decision and decision.get('state')=='ADOPT' and decision.get('authority_verified')
                and decision.get('plan_id')==request['plan_id'] and
                decision.get('formula_version')==request['formula_version'] and
                decision.get('scope')==request['scope'] and bridges_verified and
                request.get('regression_pass') is True)

def fingerprint(assets,formula,scope,code_digest):
    payload={'assets':sorted([(a.ref,a.version,a.digest,a.grid,a.time_basis) for a in assets]),
             'formula':(formula.ref,formula.version,formula.denominator,formula.unit),
             'scope':list(scope),'code_digest':code_digest}
    return sha256(json.dumps(payload,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()