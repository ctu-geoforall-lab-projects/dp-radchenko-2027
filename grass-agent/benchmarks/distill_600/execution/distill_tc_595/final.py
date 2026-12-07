from grass.tools import Tools

import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_neighbors(
        input="elevation",
        output="distill_elev_local_range_9x9",
        size=9,
        method="range",
        flags="c",
    )
