"""Extract code-only files from verified private historic archives, preserving exact bytes.
No capture, style, geometry, or original dataset is copied. Stop if source changed."""
import json,hashlib,zipfile,pathlib,sys
p=pathlib.Path(__file__).resolve().parents[1]; root=p.parent; out=p/'recovered'
rows=[
 ('private_inputs/ES-M02-tool-v0.1.zip','ES-M02-tool/roadprice.js','viewer_center_v0.1.js','center capture link'),
 ('private_inputs/ES-M02-tool-v0.1.zip','ES-M02-tool/register.py','register_v0.1.py','single-image relative line alignment'),
 ('private_inputs/ES-M02-grid-v0.2.zip','ES-M02-grid-v0.2/roadprice.js','viewer_grid_v0.2.js','grid center capture and progress'),
 ('private_inputs/ES-M02-grid-v0.2.zip','ES-M02-grid-v0.2/build_grid.py','build_grid_v0.2.py','fixed capture grid generation'),
 ('private_inputs/ES-M02-3bc_vectors.zip','M02_vectors/process.py','process_vectors_original.py','candidate morphology skeleton and vector graph'),
 ('private_inputs/ES-M02-1_viewer.html',None,'capture_control_original.html','original stand-alone correspondence viewer')]
def sha(b):return hashlib.sha256(b).hexdigest()
results=[]
for archive,member,dest,role in rows:
 f=root/archive
 with f.open('rb') as a: raw=a.read()
 if member:
  with zipfile.ZipFile(f) as z: data=z.read(member)
 else:data=raw
 destpath=out/dest
 if destpath.exists() and destpath.read_bytes()!=data:raise SystemExit('existing different: '+dest)
 destpath.write_bytes(data)
 assert destpath.read_bytes()==data
 results.append({'archive_basename':f.name,'archive_sha256':sha(raw),'member':member,'code':str(destpath.relative_to(p)),'sha256':sha(data),'bytes':len(data),'role':role,'status':'original_bytes_recovered_not_rerun'})
(p/'recovered/original_code_manifest.json').write_text(json.dumps(results,indent=2,ensure_ascii=False)+'\n')
print(f'PASS {len(results)} original code artifacts; no historical computation rerun')
