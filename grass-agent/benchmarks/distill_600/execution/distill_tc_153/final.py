from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.r_slope_aspect(
        elevation="elevation",
        slope="distill_lakes_grid_slope_pct",
        format="percent",
    )
    tools.r_mapcalc(
        expression=(
            "distill_lakes_masked_slope_pct = "
            "if(isnull(lakes), null(), distill_lakes_grid_slope_pct)"
        )
    )
