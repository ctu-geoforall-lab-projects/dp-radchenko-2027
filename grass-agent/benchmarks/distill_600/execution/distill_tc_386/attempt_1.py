from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="landuse")
    tools.r_mapcalc(
        expression="distill_landuse_builtup_mask = if(landuse == 1 || landuse == 5, 1, null())"
    )
    tools.r_grow(
        input="distill_landuse_builtup_mask",
        output="distill_landuse_builtup_grown",
        radius=3,
        metric="euclidean",
        old=1,
        new=1,
    )
    tools.r_to_vect(
        input="distill_landuse_builtup_grown",
        output="distill_landuse_builtup_polys",
        type="area",
    )
