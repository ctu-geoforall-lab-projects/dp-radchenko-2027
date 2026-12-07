from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_neighbors(input="elevation", output="distill_elev_mean_9x9", size=9, method="average")
    tools.r_neighbors(input="elevation", output="distill_elev_sd_9x9", size=9, method="stddev")
    tools.r_mapcalc(expression="distill_elev_zscore_9x9 = (elevation - distill_elev_mean_9x9) / distill_elev_sd_9x9")
