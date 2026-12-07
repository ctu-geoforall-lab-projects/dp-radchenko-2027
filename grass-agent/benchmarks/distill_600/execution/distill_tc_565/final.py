from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_to_rast(
        input="railroads",
        output="distill_railroads_grid_mask",
        use="value",
        value=1.0,
        type="line",
    )
