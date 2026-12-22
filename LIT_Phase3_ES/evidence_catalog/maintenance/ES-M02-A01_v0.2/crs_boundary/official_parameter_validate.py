#!/usr/bin/env python3
"""Compare diagnostic GSI-mirror node values with downloaded official Kanto parameters."""
import sys,json,zipfile,pathlib,hashlib
from pyproj import Transformer
from tky_grid_diagnostic import from_par
official,mirror,req,out,priv=map(pathlib.Path,sys.argv[1:6])
required=set(json.loads(req.read_text())['required_mesh_codes'])
mir=from_par(mirror)
with zipfile.ZipFile(official) as z:
    assert z.testzip() is None and len(z.namelist())==1
    content=z.read(z.namelist()[0]); text=content.decode('ascii')
assert text.splitlines()[0]=='JGD2000-TokyoDatum Ver.2.1.1'
rows={}
for l in text.splitlines():
    s=l.split()
    if len(s)==3 and s[0] in required:
        if s[0] in rows:raise ValueError("duplicate official mesh")
        rows[s[0]]=l
assert required==set(rows)==set(mir)
subset=priv/'TKY2JGD_FUJISAWA_official_subset.par'
subset.write_text('JGD2000-TokyoDatum Ver.2.1.1\nMeshCode   dB(sec)   dL(sec)\n'+'\n'.join(rows[k] for k in sorted(rows))+'\n')
ofs=from_par(subset)
same=sum(mir[k]==ofs[k] for k in required)
t=Transformer.from_crs(4612,32654,always_xy=True)
t.transform(139.45,35.35)
op=t.get_last_used_operation()
data={'official_kanto_zip_url':'https://www.gsi.go.jp/common/000185219.zip','official_zip_sha256':hashlib.sha256(official.read_bytes()).hexdigest(),'official_par_content_sha256':hashlib.sha256(content).hexdigest(),'official_subset_sha256':hashlib.sha256(subset.read_bytes()).hexdigest(),'mirror_subset_sha256':hashlib.sha256(mirror.read_bytes()).hexdigest(),'source_version':text.splitlines()[0],'official_rows_found':len(rows),'required_rows':len(required),'all_numeric_rows_identical':same==len(required),'matching_rows':same,'byte_identical_subset':subset.read_bytes()==mirror.read_bytes(),'jgd2000_to_utm_pipeline':op.definition,'jgd2000_to_utm_description':op.description,'jgd2000_to_utm_declared_accuracy_m':op.accuracy,'decision':'all interpolation values verified against GSI official ZIP; previous diagnostic geometry remains mathematically valid, no independent geodetic ground-control verification nor price production acceptance'}
out.write_text(json.dumps(data,ensure_ascii=False,indent=2));print(json.dumps(data,ensure_ascii=False,indent=2));assert same==len(required)
