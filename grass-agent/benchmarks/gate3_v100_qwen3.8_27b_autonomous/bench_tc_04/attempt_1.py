from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    # Set a 30-meter resolution raster grid for the rasterization
    tools.g_region(res=30)
    # boundary_region has no attribute table, so rasterize polygons as a
    # filled area with a constant value
    tools.v_to_rast(
        input="boundary_region",
        output="bench_region_raster",
        type="area",
        use="value",
        value=1,
    )
