from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(n=228500, s=215000, e=645000, w=630000, res=100)
    tools.r_resamp_stats(
        input="elevation",
        output="distill_elev_max_agg_100m",
        method="maximum",
    )
