from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_mapcalc(expression="distill_elev_feet_float = elevation * 3.28084")
    tools.r_neighbors(input="distill_elev_feet_float", output="distill_elev_feet_stddev", size=3, method="stddev")
