from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=100)
    tools.r_resamp_stats(
        input="elevation",
        output="distill_elev_median_100m",
        method="median",
    )
