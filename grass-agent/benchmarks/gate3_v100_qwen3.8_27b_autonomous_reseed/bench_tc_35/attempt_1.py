from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="elev_points", res=10)
    tools.v_surf_rst(
        input="elev_points",
        zcolumn="value",
        elevation="bench_interpolated_elevation",
        tension=40.0,
        smooth=0
    )
