from grass.tools import Tools
import grass.script

tools = Tools()

# Grow the non-null (water) areas of the lakes raster outward by 50 meters.
# The region resolution is 10 m, so the radius is given in map units via the -m flag.
with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.r_grow(
        input="lakes",
        output="distill_lakes_grown_50m",
        radius=50,
        metric="euclidean",
        nprocs=1,
        flags="m",
        overwrite=True,
    )
