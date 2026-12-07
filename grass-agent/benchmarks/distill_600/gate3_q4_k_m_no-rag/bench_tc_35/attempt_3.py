from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="elev_points")
    tools.v_slope_aspect(
        input="elev_points",
        zcolumn="value",
        output="bench_slope_aspect",
    )
