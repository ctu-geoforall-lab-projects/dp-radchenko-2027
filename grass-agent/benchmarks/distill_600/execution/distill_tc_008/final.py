from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="landuse")
    tools.r_clump(
        input="landuse",
        output="distill_landuse_clumps",
        title="Contiguous landuse clumps",
    )
