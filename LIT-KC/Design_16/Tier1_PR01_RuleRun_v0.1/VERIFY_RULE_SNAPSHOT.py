#!/usr/bin/env python3
import sys,json,zipfile,hashlib,math
with zipfile.ZipFile(sys.argv[1]) as z:
 assert z.testzip() is None
 d=json.loads(z.read("ES-K12/COEFFICIENT_AUDIT_MATRIX.json"))
 rec=next(x for x in d["indicators"] if x["id"]=="PR-FOREST")
 rule=next(x for x in rec["calculation_rules"] if x["rule_id"]=="RULE-PR-TIMBER-KANAGAWA-V01")
 val=next(x for x in rec["values"] if x["value_id"].startswith("VAL-11808141"))
 assert rule["rule_version"]=="1" and rule["status"]=="candidate"
 assert math.isclose(1e8/(94400*1e4),val["value"],rel_tol=1e-12)
 print(rule["rule_id"],rule["rule_version"],val["value"],"SNAPSHOT_PASS")
