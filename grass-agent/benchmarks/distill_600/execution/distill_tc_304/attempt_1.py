from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_mapcalc(
        expression="distill_elev_rel_range_float = double(elevation - 55.0) / (157.0 - 55.0)",
        overwrite=True,
    )
