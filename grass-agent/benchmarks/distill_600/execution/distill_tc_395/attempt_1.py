from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="landuse")
    tools.r_neighbors(
        input="landuse",
        output="distill_landuse_div_3x3",
        method="diversity",
        size=3,
        flags="c",
    )
