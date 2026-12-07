from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(n="228500", s="215000", e="645000", w="630000", res="20")
    tools.r_resamp_interp(
        input="elevation",
        output="distill_elev_bicubic_20m",
        method="bicubic",
    )
