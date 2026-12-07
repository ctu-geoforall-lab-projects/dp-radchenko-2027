from grass.tools import Tools

tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_watershed(
        elevation="elevation",
        threshold=1500,
        stream="distill_watershed_streams_1500",
        half_basin="distill_watershed_halfbasins_1500",
    )
