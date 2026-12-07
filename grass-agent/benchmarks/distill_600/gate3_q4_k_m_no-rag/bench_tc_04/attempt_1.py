from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=30)
    tools.v_to_rast(
        input="boundary_region",
        type="area",
        use="value",
        value=1,
        output="bench_region_raster",
    )
