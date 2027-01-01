"""G7 readonly natural and composite candidates. Never run training here."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

import numpy as np

TERRAIN = "C11_Terrain_Physical13_Final10m"
SPECTRAL = "C11_Spectral2017_Final10m"
THERMAL = "C11_LST2016_2017_Final100m"
H27 = "C11_H27_HOUSE2015_4cities_ROI"
PLATEAU = "C03_Fujisawa_PLATEAU_Buildings"
FUDE = "C11_Fude2021_4cities_ROI"
BLUEPRINT = {
    TERRAIN: ([f"b{i}" for i in range(1, 14)], list(range(1, 14)), "UNKNOWN", 10),
    SPECTRAL: ("B2 B3 B4 B5 B6 B7 B8 B8A B11 B12".split(), list(range(1, 11)), "2017", 10),
    THERMAL: (["LST_Summer_Relative", "LST_Winter_Relative"], [1, 10], "2016–2017", 100),
}
ANCHOR = (354260., 10., 0., 3919300., 0., -10.)
SHAPE = (402, 431)
RIGHTS = "GATE_HOLD_NEEDS_DIRECTOR_APPROVAL"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")


def write_csv(path, rows):
    with path.open("w", newline="") as handle:
        writer = csv.DictWriter(handle, list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


def valid_mask(values, internal, weights, nodata):
    return (internal > 0) & (weights > 0) & np.isfinite(weights) & np.isfinite(values) & (values != nodata)


def fold_masks(valid, purge):
    height, width = valid.shape
    row, col = np.indices(valid.shape)
    results = []
    for r0, r1 in ((0, height // 2), (height // 2, height)):
        for c0, c1 in ((0, width // 2), (width // 2, width)):
            test = (row >= r0) & (row < r1) & (col >= c0) & (col < c1)
            region = (row >= r0 - purge) & (row < r1 + purge) & (col >= c0 - purge) & (col < c1 + purge)
            sets = np.stack([valid & ~region, valid & test, valid & region & ~test])
            assert np.array_equal(sets.sum(axis=0), valid)
            results.append(sets)
    return np.stack(results)


def natural(root, base):
    import rasterio

    output, private = root / "safe", root / "restricted"
    profiles, support, groups, arrays = [], [], {}, {}
    for name, (bands, ix, epoch, resolution) in BLUEPRINT.items():
        path = base / (name + ".tif")
        try:
            with rasterio.open(path) as src, rasterio.open(base / (name + "__mask_weights.tif")) as mask:
                grid = src.transform.to_gdal()
                assert src.crs.to_epsg() == 32654 and src.crs == mask.crs
                assert src.transform == mask.transform and src.shape == mask.shape and src.count == mask.count
                assert (src.shape, grid) == ((41, 44), (354200., 100., 0., 3919300., 0., -100.)) if name == THERMAL else (src.shape, grid) == (SHAPE, ANCHOR)
                if name == SPECTRAL:
                    assert tuple(src.descriptions[i-1] for i in ix) == tuple(bands)
                raw, weights = src.read(ix), mask.read(ix)
                valid = valid_mask(raw, src.read_masks(ix), weights, src.nodata)
                assert len(bands) == len(ix) and valid.any(axis=(1, 2)).all()
                ids = np.arange(np.prod(src.shape), dtype=np.int32).reshape(src.shape)
                np.savez_compressed(private / (name + ".npz"), ids=ids, values=np.where(valid, raw, np.nan),
                                    valid=valid, source_weights=weights, transform=np.array(grid))
                groups[name] = dict(status="TECHNICAL_PASS", shape=list(src.shape), band_count=len(bands),
                                    all_band_valid=int(valid.all(0).sum()), mask_sha256=digest(valid.tobytes()))
                arrays[name] = valid
                for j, band in enumerate(bands):
                    native = 20 if name == SPECTRAL and band not in {"B2", "B3", "B4", "B8"} else resolution
                    support.append(dict(source=name, field=band, band_index=ix[j], observation_epoch=epoch, product_epoch="C11 archive 2026",
                                        output_grid_m=resolution, native_m=native,
                                        support=("100m native cell; no upsampling" if name == THERMAL else
                                                 "20m native S2; stored 10m, bilinear intended in C11 lineage" if native == 20 else
                                                 "10m output; neighborhood-derived terrain support retained as unresolved band metadata" if name == TERRAIN else "10m native S2"),
                                        rights=RIGHTS))
                    vals = raw[j][valid[j]]
                    profiles.append(dict(source=name, field=band, valid=int(vals.size), total=int(ids.size),
                                         missing=int(ids.size - vals.size), min=float(vals.min()), max=float(vals.max()), mean=float(vals.mean())))
        except (OSError, AssertionError, ValueError) as error:
            groups[name] = dict(status="TECHNICAL_FAIL", reason=type(error).__name__)
    assert not valid_mask(np.array([0,np.nan,np.inf,-1e30,1,1,1]), np.array([255]*6+[0]),
                          np.array([1,1,1,1,0,np.nan,1]), -1e30)[1:].any()
    assert valid_mask(np.array([0]), np.array([255]), np.array([1]), -1e30).item()
    folds = []
    if TERRAIN in arrays:
        sets = fold_masks(arrays[TERRAIN].all(0), 32)
        np.savez_compressed(private / "terrain_folds.npz", splits=sets)
        for i, masks in enumerate(sets):
            folds.append(dict(fold=f"Q{i}", train=int(masks[0].sum()), heldout=int(masks[1].sum()), purge=int(masks[2].sum()),
                              sha256=digest(masks.tobytes())))
    write_json(output / "G7_NATURAL_INPUT_CONTRACT.json", dict(groups=groups, folds=folds, forbidden=["PC1", "PC2", "PC3"],
               training_admission=RIGHTS, physical_field_names="b1–b13 only until exact mapping verified",
               spectral_qa="C11 annual median of valid dates; 15-day minimum, CloudScore+ cs_cdf >=0.60; seasonal-balance sensitivity considered in C11",
               thermal_qa="Landsat 8 relative LST; 100m; season/date coverage uneven; separate group",
               fold_scope="Terrain anchor common mask only. No combined folds/normalization or eligibility for training.",
               leakage_policy="Split before any fitting; exclude contextual native support if it touches train/test or embargo; no pooling across geography.",
               negative_checks=["nonfinite value", "nodata", "zero/invalid weight", "internal invalid", "legitimate zero retained"]))
    if profiles:
        write_csv(output / "G7_NATURAL_FIELD_PROFILE.csv", profiles)
        write_csv(output / "SOURCE_SUPPORT_AND_EPOCH.csv", support)


def finite_number(value):
    try:
        number = float(value)
        return number if np.isfinite(number) else None
    except (TypeError, ValueError):
        return None


def composite(root, base):
    import pyarrow as pa
    import pyarrow.parquet as pq
    import shapely as shp
    from pyproj import CRS

    private, output = root / "restricted", root / "safe"
    objects, qa = {}, {}
    for name in (H27, PLATEAU, FUDE):
        fields = ["feature_uid", "snapshot_row", "polygon_wkb", "properties_json"]
        source = pq.ParquetFile(base / (name + ".geoparquet"))
        geo = json.loads(source.schema_arrow.metadata[b"geo"])
        assert CRS.from_json_dict(geo["columns"]["polygon_wkb"]["crs"]).to_epsg() == 32654
        table = source.read(columns=fields)
        polys = shp.from_wkb(table["polygon_wkb"].to_pylist(), on_invalid="ignore")
        valid = shp.is_valid(polys) & np.isin(shp.get_type_id(polys), [3, 6]) & (shp.area(polys) > 0)
        props = [json.loads(item) for item in table["properties_json"].to_pylist()]
        if name == H27:
            ids = [p.get("src_id") for p in props]
        elif name == PLATEAU:
            ids = [p.get("bldg_id") for p in props]
        else:
            ids = [p.get("id") for p in props]
        assert len(set(table["feature_uid"].to_pylist())) == len(table)
        result = dict(feature_uid=table["feature_uid"], snapshot_row=table["snapshot_row"], original_id=[str(x) if x is not None else None for x in ids],
                      polygon_wkb=[wkb if good else None for wkb, good in zip(table["polygon_wkb"].to_pylist(), valid)],
                      valid=valid, area_m2=np.where(valid, shp.area(polys), np.nan))
        if name == PLATEAU:
            result.update(height_m=[finite_number(p.get("height_m")) for p in props],
                          floors_ag=[finite_number(p.get("floors_ag")) for p in props],
                          usage=[str(p["usage"]) if p.get("usage") not in (None, "") else None for p in props])
        if name == FUDE:
            result.update(edit_year=[p.get("edit_year") for p in props], publication_year=[p.get("pub_year") for p in props])
        pq.write_table(pa.table(result), private / (name + "_candidate.parquet"))
        qa[name] = dict(rows=len(table), valid=int(valid.sum()), invalid_or_empty=int((~valid).sum()),
                        missing_original_id=sum(x is None for x in ids),
                        duplicate_original_ids=len([x for x in ids if x is not None])-len({x for x in ids if x is not None}),
                        present={k: sum(x is not None for x in result[k]) for k in ("height_m","floors_ag","usage") if k in result})
        objects[name] = (np.flatnonzero(valid), polys[valid])
    hi, h = objects[H27]
    pi, p = objects[PLATEAU]
    oi, oj = shp.STRtree(p).query(h, predicate="intersects")
    area = shp.area(shp.intersection(h[oi], p[oj]))
    keep = area > 0
    oi, oj, area = oi[keep], oj[keep], area[keep]
    iou = area / (shp.area(h[oi]) + shp.area(p[oj]) - area)
    assert np.all((iou > 0) & (iou <= 1 + 1e-9))
    pq.write_table(pa.table(dict(h27_row_index=hi[oi], plateau_row_index=pi[oj], intersection_m2=area, iou=iou)),
                   private / "building_provisional_overlaps.parquet")
    overlap = dict(pairs=len(area), h27_with_overlap=len(np.unique(oi)), plateau_with_overlap=len(np.unique(oj)),
                   iou_ge_0_5=int((iou >= .5).sum()), plateau_without_positive_overlap=len(p)-len(np.unique(oj)),
                   h27_multiple=int((np.bincount(oi, minlength=len(h)) > 1).sum()),
                   plateau_multiple=int((np.bincount(oj, minlength=len(p)) > 1).sum()))
    row, col = (x.ravel() for x in np.indices(SHAPE))
    x, y = ANCHOR[0] + 10 * col, ANCHOR[3] - 10 * row
    boxes = shp.box(x, y - 10, x + 10, y)
    for name, (indices, polys) in objects.items():
        tree = shp.STRtree(polys)
        a, b = tree.query(boxes, predicate="intersects")
        area = shp.area(shp.intersection(boxes[a], polys[b]))
        positive = area > 0
        qa[name]["area_links"] = int(positive.sum())
        qa[name]["distinct_area_anchors"] = int(len(np.unique(a[positive])))
        near_a, near_b = tree.query(shp.points(x + 5, y - 5), predicate="dwithin", distance=30.)
        distance = shp.distance(shp.points(x[near_a] + 5, y[near_a] - 5), polys[near_b])
        assert (distance <= 30 + 1e-8).all() and (area[positive] <= 100 + 1e-8).all()
        qa[name]["context_links_30m"] = len(distance)
        pq.write_table(pa.table(dict(anchor_id=a[positive], object_index=indices[b[positive]], intersection_m2=area[positive],
                                     weight_of_anchor=area[positive]/100.)), private / (name + "_anchor_area.parquet"))
        pq.write_table(pa.table(dict(anchor_id=near_a, object_index=indices[near_b], center_distance_m=distance)),
                       private / (name + "_anchor_context.parquet"))
    assert shp.area(shp.intersection(shp.box(0,0,1,1), shp.box(1,0,2,1))) == 0
    assert not shp.is_valid(shp.from_wkt("POLYGON ((0 0, 1 1, 1 0, 0 1, 0 0))"))
    write_json(output / "G7_BUILDING_AND_PARCEL_TOKEN_CONTRACT.json", dict(qa=qa, overlap=overlap, rights=RIGHTS,
               building_group="One group, H27 geometry baseline OR PLATEAU geometry and attribute ablation; never concatenate",
               overlap_policy="Positive-area overlap is provisional, many-to-many. Unmatched remains unresolved; no canonical entity merge.",
               provenance={H27:"2015 building geometry; no H27 land-use labels",PLATEAU:"Fujisawa partial, 2025 product, native survey epoch unknown; roof edge; height from measuredHeight; floors/usage as provided",FUDE:"geometry features only; 2021 release and 2020 preparation metadata; no farm codes"},
               coverage="Unlinked anchor means unknown coverage/presence. No zero imputation. Area fraction is per object and must not be summed to imply union coverage.",
               private_row_link="indices are 0-based offsets into matching restricted candidates table; anchor id=row*431+col",
               context_policy="30m from anchor center to object geometry; withhold object and associated context wherever support crosses fold isolation",
               excluded=["Morphology24", "farm_code", "farm_type", "H27 land-use labels"],
               negative_checks=["touch-only excluded from area", "self-intersecting polygon invalid", "bounds on area/weights/distance"]))


if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("stage", choices=["natural", "composite"])
    cli.add_argument("run", type=Path)
    cli.add_argument("source", type=Path)
    opts = cli.parse_args()
    {"natural": natural, "composite": composite}[opts.stage](opts.run, opts.source)
