from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(vector="boundary_region", res=30)
    tools.v_to_rast(
        input="boundary_region",
        output="bench_region_raster",
        use="value",
        value=1,
    )
