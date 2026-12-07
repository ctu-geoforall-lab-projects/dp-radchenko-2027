from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=90)
    tools.r_resamp_stats(input="elevation", output="distill_elev_agg_mean_90m", method="average")
    tools.r_neighbors(input="distill_elev_agg_mean_90m", output="distill_elev_agg90m_range_3x3", size=3, method="range")
