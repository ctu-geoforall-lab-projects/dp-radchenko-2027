from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=50)
    tools.r_resamp_interp(
        input="elevation",
        output="distill_elev_cubic_50m",
        method="bicubic",
    )
    tools.r_slope_aspect(
        elevation="distill_elev_cubic_50m",
        slope="distill_slope_from_cubic_50m",
        format="degrees",
    )
