#!/usr/bin/env python3
"""Synthetic-only contract tests. No real spatial/source datasets."""
import csv
import sqlite3
import tempfile
import unittest
from pathlib import Path
from evaluate_zone_landscape import evaluate

class ESModuleContractTests(unittest.TestCase):
    def test_explicit_rate_and_policy(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d);db=p/"catalog.sqlite"; inp=p/"input.csv"
            with sqlite3.connect(db) as c:
                c.execute("CREATE TABLE indicators(item_id TEXT,coefficient_id TEXT,denominator TEXT)")
                c.execute("CREATE TABLE baseline_values(value_id TEXT,coefficient_id TEXT,unit TEXT,value TEXT,status TEXT,reference_year TEXT,region_code TEXT,rule_id TEXT)")
                c.execute("CREATE TABLE indicator_transfer_profiles(item_id TEXT,transfer_status TEXT,dependency_type_provisional TEXT)")
                for i in range(12):
                    item="PR-02" if i==0 else f"SYNTH-{i}"
                    coeff="PR-PADDY" if i==0 else f"SYNTH-C-{i}"
                    c.execute("INSERT INTO indicators VALUES (?,?,?)",(item,coeff,"paddy_area" if i==0 else "land_area"))
                    c.execute("INSERT INTO indicator_transfer_profiles VALUES (?,?,?)",(item,"Not_assessed","B"))
                c.execute("INSERT INTO baseline_values VALUES (?,?,?,?,?,?,?,?)",("V1","PR-PADDY","JPY/m2/year","2.5","candidate","2025","14205","RULE-PR-PADDY-V01"))
                for i in range(44):
                    c.execute("INSERT INTO baseline_values VALUES (?,?,?,?,?,?,?,?)",(f"V{i+2}","PR-PADDY","JPY/m2/year","1","candidate","2025","","RULE-PR-PADDY-V01"))
            with inp.open("w",encoding="utf-8",newline="") as f:
                writer=csv.writer(f)
                writer.writerow(("zone_id","landscape_class","item_id","value_id","basis","quantity","quantity_unit","accept_provisional"))
                writer.writerow(("Z01","CLASS_SYNTH","PR-02","V1","paddy_area","100","m2","yes"))
                writer.writerow(("Z02","CLASS_SYNTH","PR-02","V1","paddy_area","100","m2","no"))
                writer.writerow(("Z03","CLASS_SYNTH","PR-02","V1","paddy_area","100","ha","yes"))
                writer.writerow(("Z04","CLASS_SYNTH","PR-02","V1","land_area","100","m2","yes"))
            report=evaluate(db,inp,p/"out",region_code="14205")
            self.assertEqual(report["status_counts"],{"BLOCKED":3,"PROVISIONAL_CALCULATED":1})
            with (p/"out"/"ZONE_CLASS_INDICATOR_PREVIEW.csv").open(encoding="utf-8-sig",newline="") as f:
                results=list(csv.DictReader(f))
            self.assertEqual(results[0]["result"],"250")
            self.assertEqual(results[1]["reason"],"PROVISIONAL_CONSENT_REQUIRED")
            self.assertEqual(results[2]["reason"],"QUANTITY_UNIT_MISMATCH")
            self.assertEqual(results[3]["reason"],"DENOMINATOR_BASIS_MISMATCH")

if __name__=="__main__":unittest.main()
