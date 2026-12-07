from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(res=60)
    tools.r_resamp_interp(
        input="elevation_shade",
        output="distill_shade_cubic_60m",
        method="bicubic",
    )
