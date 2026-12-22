#!/usr/bin/env python3
"""ES-M02 A01 image manifest audit v1.0. Aggregate-only output; source images stay private."""
import argparse,csv,hashlib,io,json,pathlib,zipfile
from collections import Counter
from PIL import Image

def read_csv(z,name):
    return list(csv.DictReader(io.StringIO(z.read(name).decode('utf-8-sig'))))
def sha(b): return hashlib.sha256(b).hexdigest()
def main():
    p=argparse.ArgumentParser()
    p.add_argument('input_dir',type=pathlib.Path); p.add_argument('--out',type=pathlib.Path,required=True)
    a=p.parse_args()
    with zipfile.ZipFile(a.input_dir/'ES_M02_grid_image_audit_20261221.zip') as z:
        rows=read_csv(z,'image_manifest.csv'); grid=json.loads(z.read('es-m02-grid.geojson'))
        grid_hash=sha(z.read('es-m02-grid.geojson'))
        columns=read_csv(z,'column_summary.csv')
    with zipfile.ZipFile(a.input_dir/'ES-M02_collection_audit_20261221.zip') as z:
        collection=read_csv(z,'image_manifest.csv')
    with zipfile.ZipFile(a.input_dir/'ES-M02_Ebina_05.zip') as z:
        ebina=json.loads(z.read('manifest.json'))
        checked=[]
        for x in ebina:
            b=z.read(x['id']); size=Image.open(io.BytesIO(b)).size
            checked.append(dict(hash_match=sha(b)==x['sha256'],size_match=list(size)==[x['width'],x['height']],grid_unassigned=x['grid_id'] is None))
    s=[x['sha256'] for x in rows]; c=[x['sha256'] for x in collection]; e=[x['sha256'] for x in ebina]
    source_names=Counter(pathlib.Path(x['filename']).stem for x in rows)
    colliding=sum(pathlib.Path(x['original']).stem in source_names for x in ebina)
    cov=json.loads((a.input_dir/'all43_grid_coverage.geojson').read_text())
    grid_by_id={x['properties']['id']:x['properties'] for x in grid['features']}
    cov_by_id={x['properties']['id']:x['properties'] for x in cov['features']}
    ids_ok=set(grid_by_id)==set(cov_by_id)
    covered_counts=Counter(x['status'] for x in cov_by_id.values())
    out=dict(grid_count=len(grid_by_id),grid_geojson_sha256=grid_hash,
             two_manifests_hash_multiset_agrees=Counter(s)==Counter(c),non_ebina_records=len(rows),
             non_ebina_distinct_manifest_hashes=len(set(s)),non_ebina_duplicate_groups=sum(n>1 for n in Counter(s).values()),
             non_ebina_image_bytes_not_available=True,collection_grid_status=dict(Counter(x['grid_id'] for x in collection)),
             ebina_records=len(e),ebina_byte_hashes_verified=sum(x['hash_match'] for x in checked),
             ebina_image_sizes_verified=sum(x['size_match'] for x in checked),ebina_unassigned=sum(x['grid_unassigned'] for x in checked),
             ebina_distinct_hashes=len(set(e)),cross_manifest_exact_hash_overlap=len(set(s)&set(e)),
             ebina_original_stem_overlap_with_non_ebina=colliding,
             source_extension_difference_note='same stem does not prove pixel equality; WebP-to-PNG conversion could account for changed file hashes; source bytes required',
             columns=columns,coverage_grid_ids_agree=ids_ok,coverage_existing_status_counts=dict(covered_counts),
             coverage_table_not_independently_georeferenced=True)
    a.out.write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(out,ensure_ascii=False,indent=2))
if __name__=='__main__': main()
