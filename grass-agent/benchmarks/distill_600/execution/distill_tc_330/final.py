from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_stats_zonal(
        base="basins",
        cover="elevation",
        method="max",
        output="distill_basins_max_elev_rast",
    )
