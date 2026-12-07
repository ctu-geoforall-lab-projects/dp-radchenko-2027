from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_neighbors(
        input="elevation",
        method="stddev",
        size=5,
        output="distill_elev_stddev_5x5",
        overwrite=True,
    )
