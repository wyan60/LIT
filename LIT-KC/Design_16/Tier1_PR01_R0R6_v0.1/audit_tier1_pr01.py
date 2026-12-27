#!/usr/bin/env python3
"""Re-run read-only Tier1 A05 PR01 structure audit. Supply original ZIP path."""
import sys,zipfile,hashlib,sqlite3,tempfile,os
from pathlib import Path
p=Path(sys.argv[1]);z=zipfile.ZipFile(p);assert z.testzip() is None
print("ZIP SHA256",hashlib.sha256(p.read_bytes()).hexdigest())
with tempfile.TemporaryDirectory() as d:
 f=Path(d)/"a05.sqlite";f.write_bytes(z.read("evaluation_PRIVATE.sqlite"))
 c=sqlite3.connect(f"file:{f}?mode=ro&immutable=1",uri=True)
 assert c.execute("pragma integrity_check").fetchone()[0]=="ok"
 q="select series,status,count(*),sum(value is not null),sum(value is null) from values_long where metric_key='PR01_Forest2024' group by series,status"
 for row in c.execute(q):print(row)
