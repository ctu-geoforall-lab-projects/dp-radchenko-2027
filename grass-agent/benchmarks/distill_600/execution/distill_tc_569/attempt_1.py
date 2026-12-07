from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=10)
    tools.r_resamp_interp(
        input="elevation",
        output="distill_elev_lanczos_10m",
        method="lanczos",
    )
