from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="boundary_region", res=30)
    tools.v_to_rast(
        input="boundary_region",
        output="bench_region_raster",
        type="area",
        use="value",
        value=1,
    )
