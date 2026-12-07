from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_neighbors(
        input="elevation",
        output="distill_elev_mean_5x5",
        size=5,
        method="average",
    )
    tools.r_neighbors(
        input="elevation",
        output="distill_elev_sd_5x5",
        size=5,
        method="stddev",
    )
    tools.r_mapcalc(
        expression="distill_elev_cv_5x5 = distill_elev_sd_5x5 / distill_elev_mean_5x5"
    )
