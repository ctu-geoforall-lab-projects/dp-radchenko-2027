from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=100)
    tools.r_resamp_stats(input="elevation", output="distill_elev_max_100m", method="maximum")
    tools.r_resamp_stats(input="elevation", output="distill_elev_min_100m", method="minimum")
    tools.r_mapcalc(expression="distill_elev_range_100m = distill_elev_max_100m - distill_elev_min_100m")
