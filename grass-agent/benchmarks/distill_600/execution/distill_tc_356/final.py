from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_mkgrid(
        map="distill_elev_grid_10x10",
        grid="10,10",
        position="region",
        type="area",
    )
