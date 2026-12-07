from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_stats_zonal(
        base="landuse",
        cover="elevation",
        method="median",
        output="distill_landuse_median_elev",
        overwrite=True,
    )
