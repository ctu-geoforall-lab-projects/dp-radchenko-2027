from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_mask(raster="landuse", maskcats="5")
    tools.r_mapcalc(expression="distill_forest_elevation_only = elevation")
    tools.r_mask(flags="r")
