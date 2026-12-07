from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_mapcalc(
        expression="distill_elev_zscore_masked = if(landuse == 7 || !isnull(lakes), null(), (elevation - 110.0) / 20.0)"
    )
