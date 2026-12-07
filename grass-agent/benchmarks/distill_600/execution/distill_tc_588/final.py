from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(n="228500", s="215000", e="645000", w="630000", res="50")
    tools.r_resamp_stats(
        input="elevation",
        output="distill_elev_agg_max_50m",
        method="maximum",
    )
