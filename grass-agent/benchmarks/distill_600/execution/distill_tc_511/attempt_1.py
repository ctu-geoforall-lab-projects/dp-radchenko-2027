from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="soils")
    tools.r_stats_zonal(
        base="soils",
        cover="elevation",
        method="mode",
        output="distill_soils_mode_elev",
    )
