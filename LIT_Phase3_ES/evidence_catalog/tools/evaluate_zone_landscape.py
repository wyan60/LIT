#!/usr/bin/env python3
"""ES-M01: cautious Zone × landscape × indicator preview (stdlib only).

Read-only LIT-ES integrated catalog. Explicit value_id, quantity, basis and
provisional consent required. Does not select coefficients, infer landscape
crosswalks, modify reference SQLite, or grant scientific approval.
"""
import argparse, csv, json, math, sqlite3
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

ROOT=Path(__file__).resolve().parents[1]
REQUIRED=("zone_id","landscape_class","item_id","value_id","basis","quantity","quantity_unit","accept_provisional")
RATE_UNITS={
 "JPY/m2":("m2","JPY"),"JPY/m2/year":("m2","JPY/year"),
 "t-C/m2":("m2","t-C"),"t-CO2/m2/year":("m2","t-CO2/year"),
 "t-CO2/household/year":("household","t-CO2/year"),
 "MJ/m2/year":("m2","MJ/year")
}

def load_input(path):
    with path.open(newline="",encoding="utf-8-sig") as f:
        reader=csv.DictReader(f)
        if not reader.fieldnames or not set(REQUIRED)<=set(reader.fieldnames):
            raise ValueError("CSV columns required: "+", ".join(REQUIRED))
        return list(reader)

def evaluate(catalog_db,input_csv,output_dir,region_code=None):
    if not catalog_db.is_file():raise FileNotFoundError(str(catalog_db))
    rows=load_input(input_csv)
    if not rows:raise ValueError("Empty input CSV")
    uri="file:"+quote(str(catalog_db.resolve()),safe="/")+"?mode=ro"
    con=sqlite3.connect(uri,uri=True)
    con.row_factory=sqlite3.Row
    try:
        tables={x[0] for x in con.execute("SELECT name FROM sqlite_master WHERE type='table'")}
        if not {"indicators","baseline_values","indicator_transfer_profiles"}<=tables:
            raise ValueError("Expected a generated LIT-ES integrated catalog SQLite")
        indicators={x["item_id"]:dict(x) for x in con.execute("SELECT * FROM indicators")}
        values={x["value_id"]:dict(x) for x in con.execute("SELECT * FROM baseline_values")}
        transfer={x["item_id"]:dict(x) for x in con.execute("SELECT * FROM indicator_transfer_profiles")}
        if (len(indicators),len(values),len(transfer))!=(12,45,12):
            raise ValueError("Unexpected catalog cardinality")
        output=[];seen=set()
        for line,row in enumerate(rows,2):
            z=(row["zone_id"] or "").strip()
            lc=(row["landscape_class"] or "").strip()
            item=(row["item_id"] or "").strip()
            vid=(row["value_id"] or "").strip()
            basis=(row["basis"] or "").strip()
            if not all((z,lc,item,vid)):raise ValueError(f"row {line}: missing identifier")
            key=(z,lc,item)
            if key in seen:raise ValueError(f"row {line}: duplicate zone/class/item")
            seen.add(key)
            try:
                qty=float(row["quantity"])
            except (ValueError,TypeError):
                raise ValueError(f"row {line}: nonnumeric quantity")
            if not math.isfinite(qty) or qty<0:
                raise ValueError(f"row {line}: quantity must be finite and nonnegative")
            q_unit=(row["quantity_unit"] or "").strip()
            indicator=indicators.get(item);coeff=values.get(vid)
            status="BLOCKED";reason="";computed="";out_unit=""
            if not indicator:reason="UNKNOWN_INDICATOR"
            elif not coeff:reason="UNKNOWN_BASELINE_VALUE"
            elif indicator["coefficient_id"]!=coeff["coefficient_id"]:
                reason="COEFFICIENT_INDICATOR_MISMATCH"
            elif coeff["rule_id"] in ("RULE-EN-HOUSEHOLD-K14-V01", "RULE-PR-GH-K15-FOOTPRINT-V01"):
                reason="ES_K19_UNRESOLVED_VALUE_BLOCKED"
            elif basis!=indicator["denominator"]:
                reason="DENOMINATOR_BASIS_MISMATCH"
            elif (row["accept_provisional"] or "").strip().lower() not in ("yes","true","1"):
                reason="PROVISIONAL_CONSENT_REQUIRED"
            elif transfer[item]["transfer_status"]!="Not_assessed":
                reason="TRANSFER_POLICY_CHANGED_REVIEW_REQUIRED"
            elif (coeff.get("region_code") or "").strip() and (
                    not region_code or str(region_code)!=(coeff["region_code"] or "").strip()):
                reason="SOURCE_REGION_MISMATCH_OR_UNSPECIFIED"
            elif coeff["unit"] not in RATE_UNITS:
                reason="UNSUPPORTED_RATE_UNIT"
            elif RATE_UNITS[coeff["unit"]][0]!=q_unit:
                reason="QUANTITY_UNIT_MISMATCH"
            else:
                try:
                    rate=float(coeff["value"])
                    product=rate*qty
                    if not math.isfinite(rate) or not math.isfinite(product):raise ValueError()
                    computed=format(product,".15g")
                    out_unit=RATE_UNITS[coeff["unit"]][1]
                    status="PROVISIONAL_CALCULATED"
                    reason="NOT_SCIENTIFICALLY_APPROVED"
                except (ValueError,TypeError,OverflowError):
                    reason="INVALID_COEFFICIENT_VALUE"
            output.append({
                "zone_id":z,"landscape_class":lc,"item_id":item,
                "basis":basis,"quantity":format(qty,".15g"),"quantity_unit":q_unit,
                "value_id":vid,"coefficient_status":coeff["status"] if coeff else "",
                "coefficient_reference_year":coeff["reference_year"] if coeff else "",
                "coefficient_region_code":coeff["region_code"] if coeff else "",
                "dependency_type_provisional":transfer[item]["dependency_type_provisional"] if item in transfer else "",
                "result":computed,"result_unit":out_unit,
                "evaluation_status":status,"reason":reason
            })
        if output_dir.exists():
            raise FileExistsError("Refusing to overwrite output directory: "+str(output_dir))
        output_dir.mkdir(parents=True)
        result_path=output_dir/"ZONE_CLASS_INDICATOR_PREVIEW.csv"
        with result_path.open("w",newline="",encoding="utf-8-sig") as f:
            w=csv.DictWriter(f,fieldnames=list(output[0]));w.writeheader();w.writerows(output)
        counts=dict(sorted(Counter(r["evaluation_status"] for r in output).items()))
        summary={"time_utc":datetime.now(timezone.utc).isoformat(),
                 "mode":"PREVIEW_ONLY","scientific_approval":"NOT_GRANTED",
                 "n_rows":len(output),"status_counts":counts,
                 "blocked_reasons":dict(sorted(Counter(r["reason"] for r in output if r["evaluation_status"]=="BLOCKED").items())),
                 "note":"No automatic coefficient selection, transfer approval, or scientific validation."}
        (output_dir/"PREVIEW_SUMMARY.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False),encoding="utf-8")
        print("ES_M01_EVALUATION_COMPLETED")
        print("Rows:",len(output),"Statuses:",counts)
        print("Blocked reasons:",summary["blocked_reasons"])
        print("Output:",result_path)
        return summary
    finally:con.close()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--catalog-db",type=Path,required=True)
    p.add_argument("--input",type=Path,required=True)
    p.add_argument("--output-dir",type=Path,required=True)
    p.add_argument("--region-code",default=None,
                   help="Exact source region code; cannot authorize cross-region transfer")
    args=p.parse_args()
    evaluate(args.catalog_db.expanduser(),args.input.expanduser(),args.output_dir.expanduser(),args.region_code)

if __name__=="__main__":main()
