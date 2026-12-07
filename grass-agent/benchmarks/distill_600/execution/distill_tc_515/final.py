from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=80)
    tools.r_resamp_stats(input="elevation", output="distill_elev_mean_80m", method="average")
