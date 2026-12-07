from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_mask(raster="soils", maskcats="53513")
    tools.r_mapcalc(expression="distill_elev_in_soil_53513 = elevation")
    tools.r_mask(flags="r")
