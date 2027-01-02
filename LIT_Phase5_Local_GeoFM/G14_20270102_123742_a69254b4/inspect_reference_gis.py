import argparse
import json
from pathlib import Path
from time import perf_counter

import geopandas as gpd
import numpy as np
import shapely


def inspect_layer(path, points):
    layer = gpd.read_file(path, columns=[])
    if layer.crs is None or layer.empty:
        raise ValueError("Candidate has no declared CRS or features")
    polygons = layer.to_crs(32654).geometry
    geometry = polygons[polygons.geom_type.isin(["Polygon", "MultiPolygon"]) & polygons.is_valid]
    index = geometry.sindex
    covered = {}
    for fold, xy in points.items():
        point_indexes, _ = index.query(shapely.points(xy), predicate="covered_by")
        covered[fold] = int(np.unique(point_indexes).size)
    return {
        "declared_epsg": layer.crs.to_epsg(),
        "features": len(layer),
        "geometry_types": sorted(set(layer.geom_type)),
        "valid_polygon_features": len(geometry),
        "fold_points_covered_by_valid_geometry": covered,
        "position_accuracy_validated": False,
    }


def main():
    parser = argparse.ArgumentParser(description="Inspect candidate GIS and point coverage in the closed workspace")
    parser.add_argument("li_stage13", type=Path)
    parser.add_argument("g13_coordinate_npz", type=Path)
    parser.add_argument("g7_terrain_npz", type=Path)
    args = parser.parse_args()
    started = perf_counter()
    with np.load(args.g13_coordinate_npz, allow_pickle=False) as saved:
        indices = {fold: saved[f"{fold}_NATURAL_ONLY_xy"] for fold in ("Q1", "Q2", "Q3")}
    if {k: v.shape for k, v in indices.items()} != {"Q1": (90, 2), "Q2": (84, 2), "Q3": (90, 2)}:
        raise ValueError("Unexpected inherited fold locations")
    with np.load(args.g7_terrain_npz, allow_pickle=False) as saved:
        west, xstep, shear_x, north, shear_y, ystep = saved["transform"]
    if (xstep, shear_x, shear_y, ystep) != (10, 0, 0, -10) or not np.isfinite([west, north]).all():
        raise ValueError("Unexpected inherited EPSG:32654 grid transform")
    points = {}
    for fold, rc in indices.items():
        if not np.issubdtype(rc.dtype, np.integer) or (rc < 0).any() or (rc >= [402, 431]).any():
            raise ValueError("Unexpected inherited row/column index")
        points[fold] = np.column_stack((west + (rc[:, 1] + .5) * xstep,
                                        north + (rc[:, 0] + .5) * ystep))
    references = {
        "LU_1954_CLIP": "layers/landuse/vector/1954/s29clip.shp",
        "LU_2000_CLIP": "layers/landuse/vector/2000/h12clip.shp",
        "LEGACY_YATO_EIGHT": "layers/context/yatos_source_utm54_PRIVATE.geojson",
    }
    result = {key: inspect_layer(args.li_stage13 / name, points) for key, name in references.items()}
    print(json.dumps({"geometry": result, "scope": "read-only original footprints, before pair matching",
                      "seconds": round(perf_counter() - started, 6), "pairs_generated": 0,
                      "model_arrays_read": 0}, indent=2))


if __name__ == "__main__":
    main()
