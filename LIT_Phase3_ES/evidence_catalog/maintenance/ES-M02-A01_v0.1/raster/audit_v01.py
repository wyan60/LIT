#!/usr/bin/python3
"""Read-only inspection of prior raster/vector candidates and private OCR pilot.
Does not publish images, exact geometries, OCR tokens or candidate prices."""
import hashlib, io, json, math, re, subprocess, sys, tempfile, zipfile
from pathlib import Path
from collections import Counter
from statistics import mean
import numpy as np
from osgeo import gdal
from PIL import Image
from pyproj import Transformer
import PIL, pyproj

def sha(p):
    h=hashlib.sha256()
    with open(p,"rb") as f:
        for c in iter(lambda:f.read(1048576),b""):h.update(c)
    return h.hexdigest()

def ras(path):
    ds=gdal.Open(str(path))
    assert ds is not None, path
    gt=list(ds.GetGeoTransform())
    sr=ds.GetSpatialRef()
    return ds, {"size":[ds.RasterXSize,ds.RasterYSize], "bands":ds.RasterCount,
                "epsg":sr.GetAuthorityCode(None) if sr else None, 
                "geotransform":gt,
                "pixel_resolution_m":[math.hypot(gt[1],gt[4]),math.hypot(gt[2],gt[5])],
                "pixel_area_m2":abs(gt[1]*gt[5]-gt[2]*gt[4])}

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    inp=Path(cfg["input_root"]); pub=Path(cfg["public_output"]); pri=Path(cfg["private_output"])
    pub.mkdir(exist_ok=True); pri.mkdir(exist_ok=True)
    fkeys=["geotiff","mosaic","georef_audit","vector_zip","source_ocr_zip"]
    paths=[inp/cfg[k] for k in fkeys]
    for col in cfg["colors"]:
        paths.extend([inp/f"ES-M02_{col}_candidate.tif",inp/f"ES-M02_{col}_candidate(1).tif"])
    paths.extend([inp/"ES-M02_color_candidates.png",inp/"ES-M02_color_candidates(1).png"])
    manifest=[{"filename":p.name,"bytes":p.stat().st_size,"sha256":sha(p)} for p in paths]
    hashes={a["filename"]:a["sha256"] for a in manifest}
    dups=[[a["filename"],b["filename"]] for i,a in enumerate(manifest) for b in manifest[i+1:] if a["sha256"]==b["sha256"]]
    base, base_meta=ras(inp/cfg["geotiff"])
    with Image.open(inp/cfg["mosaic"]) as im:mosaic_size=list(im.size)
    georef=json.loads((inp/cfg["georef_audit"]).read_text())
    gt=base_meta["geotransform"]
    # Audit JSON uses affine [a,b,c,d,e,f] whereas GDAL uses [c,a,b,f,d,e].
    aff=georef["transform"]
    geo_aff_equal=bool(np.allclose(gt,[aff[2],aff[0],aff[1],aff[5],aff[3],aff[4]],rtol=0,atol=1e-10))
    assert geo_aff_equal and base_meta["epsg"]=="32654"
    colors=cfg["colors"]
    mask_stats={}
    with zipfile.ZipFile(inp/cfg["vector_zip"]) as z:
        prior=json.loads(z.read("M02_vectors/audit.json"))
        features=json.loads(z.read(cfg["vector_member"]))["features"]
        masks={}
        for color in colors:
            m,meta=ras(inp/f"ES-M02_{color}_candidate.tif")
            counts=Counter()
            # Avoid memory overhead of per-pixel Python counting; process by row chunks.
            arr=m.ReadAsArray()
            for i,val in enumerate(np.bincount(arr.ravel(),minlength=256)):
                if val:counts[str(i)]=int(val)
            masks[color]=arr>0
            # Read zipped skeleton bytes using virtual filesystem; no input modification.
            sm,smeta=ras("/vsizip/"+str((inp/cfg["vector_zip"]).resolve())+"/M02_vectors/"+color+"_skeleton.tif")
            sk=sm.ReadAsArray()>0
            ms_same=meta=={**base_meta,"bands":meta["bands"]}
            sk_same=(smeta==meta)
            pix=int(masks[color].sum()); skpix=int(sk.sum())
            assert pix==prior[color]["input_pixels"], (pix,prior[color])
            assert skpix==prior[color]["skeleton_pixels"]
            assert ms_same and sk_same
            fs=[f for f in features if f["properties"].get("color")==color]
            assert len(fs)==prior[color]["segments"]
            tr=Transformer.from_crs(4326,32654,always_xy=True)
            inv=gdal.InvGeoTransform(tuple(gt))
            measured=[]; attr=[]; outside=0; vertices=0; lengths=[]
            for f in fs:
                coords=np.array(f["geometry"]["coordinates"],dtype=float)
                assert f["geometry"]["type"]=="LineString" and len(coords)>=2
                x,y=tr.transform(coords[:,0],coords[:,1]); x=np.array(x); y=np.array(y)
                measured.append(float(np.hypot(np.diff(x),np.diff(y)).sum()))
                attr.append(float(f["properties"]["length_m"]))
                col=inv[0]+inv[1]*x+inv[2]*y; row=inv[3]+inv[4]*x+inv[5]*y
                outside+=int(((col<0)|(col>=base.RasterXSize)|(row<0)|(row>=base.RasterYSize)).sum())
                vertices+=len(coords)
            err=np.abs(np.array(measured)-np.array(attr))
            mask_stats[color]={"mask_grid_matches_base":ms_same,"skeleton_grid_matches_mask":sk_same,
                "mask_value_histogram":dict(counts),"mask_nonzero_pixels":pix,"skeleton_nonzero_pixels":skpix,
                "skeleton_outside_original_mask_pixels":int((sk & ~masks[color]).sum()),
                "candidate_segments":len(fs),"candidate_total_length_m_recomputed":round(sum(measured),2),
                "candidate_total_length_attr_m":round(sum(attr),2),"max_attribute_length_abs_error_m":round(float(err.max()),6),
                "segment_length_quantile_m":dict(zip(["p10","p50","p90"],np.quantile(measured,[.1,.5,.9]).round(3).tolist())),
                "vertices":vertices,"vertices_outside_raster":outside,
                "all_price_fields_null":all(f["properties"].get("price_yen_m2") is None for f in fs),
                "unverified_status_counts":dict(Counter(f["properties"].get("status") for f in fs)),
                "distinct_segment_ids":len({f["properties"].get("id") for f in fs}),
                "prior_audit":prior[color]}
        overlap=int((masks[colors[0]] & masks[colors[1]]).sum())
    # OCR pilot: restricted to provided raw screenshots, no tokens included in public output.
    ocr=cfg["ocr"]; ocr_summ=[]; raw=[]
    with zipfile.ZipFile(inp/cfg["source_ocr_zip"]) as z:
        for i,name in enumerate(sorted(n for n in z.namelist() if n.lower().endswith((".webp",".png",".jpg",".jpeg")))):
            with Image.open(io.BytesIO(z.read(name))) as im:
                size=im.size
                im=im.convert("RGB").resize((size[0]*ocr["scale"],size[1]*ocr["scale"]))
                filename=pri/f"ocr_input_{i+1:02d}.png"; im.save(filename)
            cmd=["tesseract",str(filename),"stdout","-l",ocr["lang"],"--psm",str(ocr["psm"]),"tsv"]
            p=subprocess.run(cmd,capture_output=True,text=True,check=False,timeout=40)
            (pri/f"ocr_{i+1:02d}.tsv").write_text(p.stdout)
            hits=[]
            for line in p.stdout.splitlines()[1:]:
                a=line.split("\t",11)
                if len(a)==12 and re.fullmatch(ocr["digit_pattern"],a[11].strip()):
                    hits.append({"raw":a[11],"confidence":float(a[10]),"bbox_scaled":[int(a[k]) for k in range(6,10)]})
            raw.append({"filename":name,"candidates":hits})
            conf=[h["confidence"] for h in hits]
            ocr_summ.append({"image":name,"size":list(size),"returncode":p.returncode,
                            "numeric_token_candidates":len(hits),"mean_confidence":round(mean(conf),2) if conf else None,
                            "stderr_attached_private":bool(p.stderr)})
            (pri/f"ocr_{i+1:02d}.stderr").write_text(p.stderr)
    (pri/"ocr_raw_candidates.json").write_text(json.dumps(raw,indent=2,ensure_ascii=False))
    result={"status":"prior candidate audit only; no approved data or estimated land values",
            "software":{"python":sys.version.split()[0],"gdal":gdal.VersionInfo(),"numpy":np.__version__,
                        "pyproj":pyproj.__version__,"pillow":PIL.__version__,
                        "tesseract":subprocess.run(["tesseract","--version"],capture_output=True,text=True).stdout.splitlines()[0]},
            "mosaic_dimensions":mosaic_size,"geotiff":base_meta,"georef_affine_matches_prior":geo_aff_equal,
            "georef_internal_fit":{"control_points":georef["control_points"],"rmse_m":georef["rmse_m"],"max_m":georef["max_m"],
                                   "status":georef["status"],"independent_control_check":False},
            "duplicate_file_pairs":dups,"input_manifest":manifest,"colors":mask_stats,
            "mask_overlap_pixels":overlap,"candidate_count_total":len(features),
            "ocr_pilot":{"config":ocr,"per_image":ocr_summ,"total_numeric_candidates":sum(x["numeric_token_candidates"] for x in ocr_summ),
                         "validation":"not validated; tokens may be contour labels, annotations, road IDs, price digits or OCR errors. No association to roads or price units; no values released."}}
    # Explicitly verify no candidate road outside the underlying raster.
    assert all(v["vertices_outside_raster"]==0 for v in mask_stats.values())
    (pub/"audit_result.json").write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print("PASS raster geometry and candidate-count consistency; independent georeferencing, OCR semantics and road matching remain pending.")
    print(json.dumps({k:result[k] for k in ["mosaic_dimensions","georef_internal_fit","duplicate_file_pairs","colors","mask_overlap_pixels","candidate_count_total","ocr_pilot"]},indent=2,ensure_ascii=False))

if __name__=="__main__":main()
