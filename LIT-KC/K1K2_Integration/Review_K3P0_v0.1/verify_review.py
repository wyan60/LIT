#!/usr/bin/env python3
# Read-only review audit. Reuses K1/K2 source tables; does not write to any formal DB.
from pathlib import Path
import csv
p=Path(__file__).parent
for name,expected in [('K1_DECISION_REVIEW.csv',19),('K3_12_INDICATOR_PREFLIGHT.csv',12),('K3_PILOT_GATE.csv',3),('VALIDATION_RESULTS.csv',16)]:
 with (p/name).open(encoding='utf-8-sig') as f: rows=list(csv.DictReader(f))
 assert len(rows)==expected,(name,len(rows))
print('4/4 output cardinality tests PASS; no model fit performed')
