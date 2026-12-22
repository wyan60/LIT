from pathlib import Path
import sys,zipfile,hashlib,json
d=Path(sys.argv[1]);out=d/'delivery'/'ES-M02-A07_PRIVATE_PR0506_v0.1.zip'
paths=[(p,p.relative_to(d/'results_PRIVATE').as_posix())for p in (d/'results_PRIVATE').iterdir() if p.is_file()]
paths += [(p,'workflow/'+p.name)for p in d.iterdir() if p.is_file()]
paths += [(p,'source_snapshots/'+p.name)for p in (d/'private').iterdir() if p.is_file()]
assert len(set(n for _,n in paths))==len(paths)
with zipfile.ZipFile(out,'x',zipfile.ZIP_DEFLATED,compresslevel=6) as z:
 for p,n in paths:z.write(p,n)
 z.writestr('SHA256SUMS.txt',''.join(hashlib.sha256(p.read_bytes()).hexdigest()+'  '+n+'\n' for p,n in paths))
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None
 for p,n in paths:assert z.read(n)==p.read_bytes(),n
print(len(paths),'members byte equal; CRC PASS',out.stat().st_size)
