from grass.tools import Tools

tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_slope_aspect(
        elevation="elevation",
        tcurvature="distill_elev_tcurv_native",
    )
