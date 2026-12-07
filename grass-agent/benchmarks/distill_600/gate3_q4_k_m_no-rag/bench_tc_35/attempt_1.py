from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="elev_points")
    tools.v_surf_tension(
        input="elev_points",
        zcolumn="value",
        output="bench_interpolated_elevation",
    )
