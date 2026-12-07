from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.r_to_vect(
        input="lakes",
        output="distill_lakes_polygons_smooth",
        type="area",
        flags="s",
    )
