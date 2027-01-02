"""Prepare only closed, source-bounded aggregate tokens from the pinned CP932 survey."""
import csv
import hashlib
import io
import json
import re
import unicodedata
from pathlib import Path

import numpy as np
from pyproj import Transformer


def prepare(private, regions, xy, grid, width, rectangle_ok, encode):
    payload=np.zeros((len(xy),2,width),dtype=np.float32)
    mask=np.zeros((len(xy),2),dtype=bool)
    locator=private/"text_locator.json"
    if not locator.is_file():
        return payload,mask,{"status":"HOLD_NO_VERIFIED_LOCAL_TEXT_ADAPTER","group":"T-01","usable_records":0}
    record=json.loads(locator.read_text())
    data=Path(record["path"]).read_bytes()
    expected="d956031e27e1d4fb187469709c78d7386e69b436638c465fcc095234cb7f5b07"
    if record["sha256"]!=expected or hashlib.sha256(data).hexdigest()!=expected:
        raise ValueError("Unrecognized historical TXT edition")
    reader=csv.DictReader(io.StringIO(data.decode("cp932")),delimiter="\t")
    fields={"ET-ID","学籍番号","緯度","経度","コメント"}
    if not fields.issubset(reader.fieldnames or []):
        raise ValueError("Unrecognized historic source schema")
    transform=Transformer.from_crs(4326,32654,always_xy=True)
    records=[]
    assigned={}
    by_comment={}
    blocked=set()
    missing=0; total=0
    # Identifiers and plain text exist only in memory for grouping and minimization.
    for row in reader:
        total+=1
        author=row["学籍番号"].strip()
        value=unicodedata.normalize("NFKC",row["コメント"] or "").strip()
        value=re.sub(r"https?://\S+|[\w.+-]+@[\w.-]+\.[\w-]+|[0-9０-９]+"," ",value)
        value=" ".join(value.split())
        if not author or not value:
            missing+=1
            continue
        try:
            lon,lat=float(row["経度"]),float(row["緯度"])
            x,y=transform.transform(lon,lat,errcheck=True)
        except (ValueError,TypeError):
            blocked.add(author)
            missing+=1
            continue
        i=int(np.floor((grid[3]-y)/100));j=int(np.floor((x-grid[0])/100))
        tile=(i,j)
        eligible=[k for k,region in enumerate(regions) if rectangle_ok(region,10*j,10*i,10*j+10,10*i+10)]
        if len(eligible)!=1:
            blocked.add(author)
            continue
        phase=eligible[0]
        assigned.setdefault(author,set()).add(phase)
        # Text repeats cannot place a memorized document on both sides of the split.
        fingerprint=hashlib.sha256(value.encode()).digest()
        by_comment.setdefault(fingerprint,set()).add(phase)
        records.append((tile,author,value,phase,fingerprint))
    if total!=1748:
        raise ValueError("Unexpected historic TXT record count")
    same_split=[r for r in records if r[1] not in blocked and len(assigned[r[1]])==1 and len(by_comment[r[-1]])==1]
    tiles={}
    for tile,author,value,phase,_ in same_split:
        tiles.setdefault(tile,{}).setdefault(author,[]).append(value)
    tile_counts=[0,0];anchor_counts=[0,0];record_counts=[0,0]
    all_norms=[]
    for (i,j),people in sorted(tiles.items()):
        # Do not expose a text feature for an individual point or a small contributor group.
        if len(people)<3:
            continue
        ix=np.flatnonzero((xy[:,0]//10==i)&(xy[:,1]//10==j))
        if not len(ix):
            continue
        author_hash_vectors=[];author_len_vectors=[]
        for docs in people.values():
            author_hash_vectors.append(np.stack([encode(t,"hashed") for t in docs]).mean(0))
            author_len_vectors.append(np.stack([encode(t,"length") for t in docs]).mean(0))
        avg_hash=np.stack(author_hash_vectors).mean(0)
        avg_len=np.stack(author_len_vectors).mean(0)
        payload[ix,0]=avg_hash;payload[ix,1]=avg_len
        mask[ix]=True
        phase=0 if regions[0][10*i,10*j] else 1
        tile_counts[phase]+=1;anchor_counts[phase]+=len(ix);record_counts[phase]+=sum(map(len,people.values()))
        all_norms.append([float(np.linalg.norm(avg_hash)),float(np.linalg.norm(avg_len))])
    ready=min(anchor_counts)>0
    info={"status":"READY_PRIVATE_AGGREGATE_TEXT" if ready else "HOLD_TEXT_NOT_PRESENT_IN_BOTH_ELIGIBLE_FOLDS",
          "group":"T-01","source_sha256":expected,"source_records":total,"schema_records_without_usable_comment_or_group":missing,
          "records_after_support_group_and_exact_duplicate_filters":len(same_split),
          "tiles_train_heldout":tile_counts,"anchors_train_heldout":anchor_counts,"records_train_heldout":record_counts,
          "support":"100m aggregate point context, minimum three contributor groups; point coordinates are never labels or public artifacts",
          "time":"2006-06-30 administrative assignment only; observation day unknown",
          "encoder":"length/word-count/presence or signed char 2-3gram hashing, 36 bins; no corpus-wide vocabulary or external model",
          "encoder_norms_aggregate":np.mean(all_norms,axis=0).tolist() if all_norms else None}
    if not ready:
        payload.fill(0);mask.fill(False)
    return payload,mask,info
