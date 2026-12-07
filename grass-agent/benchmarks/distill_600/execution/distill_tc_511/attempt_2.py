from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="soils")
    tools.r_mode(
        base="soils",
        cover="elevation",
        output="distill_soils_mode_elev",
    )
