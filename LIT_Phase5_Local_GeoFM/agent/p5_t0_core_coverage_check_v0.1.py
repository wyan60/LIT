#!/usr/bin/env python3
"""Non-destructive verification of 13-band T0 coverage on eight original operational-core polygons.
Requires rasterio, shapely, numpy. Only aggregate counts are printed; no source geometries exported.
Usage: python p5_t0_core_coverage_check.py PHYSICAL13.tif PRIVATE_SOURCE_POLYGONS.geojson
The private polygon file must already be authorized and georeferenced to raster CRS.
"""
import sys,json,hashlib
import numpy as np
import rasterio
from rasterio.features import rasterize
from shapely.geometry import shape
if len(sys.argv)!=3:
    raise SystemExit(__doc__)
with open(sys.argv[2],encoding="utf-8") as f:
    geo=json.load(f)
with rasterio.open(sys.argv[1]) as ds:
    assert ds.count==13 and ds.crs.to_epsg()==32654, "Unexpected T0 raster schema"
    bands=ds.read(masked=False)
    valid=np.all(np.isfinite(bands)&(bands!=ds.nodata),axis=0)
    total=0
    covered=np.zeros(ds.shape,np.uint8)
    for feature in sorted(geo["features"],key=lambda f:f["properties"]["entity_id"]):
        geom=shape(feature["geometry"])
        part=rasterize([(geom,1)],out_shape=ds.shape,transform=ds.transform).astype(bool)
        covered+=part.astype(np.uint8)
        n=int(part.sum());v=int((part&valid).sum());total+=n
        print(feature["properties"]["entity_id"],"raster_cells=",n,"13band_valid=",v,"conditional_valid_pct=",round(100*v/n,3) if n else None)
    assert int(covered.max())==1,"Overlapping operational polygons detected"
    print("total_8_core_cells=",total)
print("source_raster_sha256=",hashlib.sha256(open(sys.argv[1],"rb").read()).hexdigest())
