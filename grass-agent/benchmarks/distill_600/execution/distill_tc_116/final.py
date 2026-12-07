from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(vector="boundary_state", res="1000")
    tools.r_resamp_interp(
        input="elevation",
        output="distill_state_elev_cubic_1km",
        method="bicubic",
    )
    tools.r_slope_aspect(
        elevation="distill_state_elev_cubic_1km",
        slope="distill_state_slope_1km",
        format="degrees",
    )
