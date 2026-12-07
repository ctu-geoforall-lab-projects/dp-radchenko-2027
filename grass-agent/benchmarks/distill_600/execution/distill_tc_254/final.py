from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="boundary_state", res=1000)
    tools.r_resamp_interp(
        input="elevation",
        output="distill_state_elev_bilinear_1km",
        method="bilinear",
    )
