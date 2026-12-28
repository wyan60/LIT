# Reproducible minimal bridge patch (v0.3 only; apply in a copy)
from pathlib import Path
import hashlib, sys
p=Path(sys.argv[1]); raw=p.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='78fb21460b07bd4242b29a47ccfe7fef120ad3bbab0b31e94c1d564600ea52eb'
s=raw.decode('utf-8')
a="if(!id){set('meta'"; b="if(!id){history.replaceState(null,'','?z03=all&module='+encodeURIComponent(qs.get('module')||'M01'));set('meta'"
assert s.count(a)==1; s=s.replace(a,b)
a=".sort((a,b)=>Number(b.area_m2)-Number(a.area_m2)).slice(0,12)"; b=".sort((a,b)=>Number(b.area_m2)-Number(a.area_m2))"
assert s.count(a)==1; s=s.replace(a,b)
out=s.encode('utf-8'); assert hashlib.sha256(out).hexdigest()=='1999238c8242ce8eb1375f42b5275fa4351f26dba3e30fa822e8457652a1dc74'
# output separately, never overwrite input
q=Path(sys.argv[2]); assert not q.exists(); q.write_bytes(out)
