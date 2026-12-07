from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="boundary_region", res=250)
    tools.r_resamp_interp(
        input="elevation",
        output="distill_region_elev_250m",
        method="bilinear",
    )
    tools.r_slope_aspect(
        elevation="distill_region_elev_250m",
        slope="distill_region_slope_250m",
        format="degrees",
    )
