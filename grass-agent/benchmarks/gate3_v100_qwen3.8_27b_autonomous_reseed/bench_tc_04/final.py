from grass.tools import Tools
tools = Tools()
import grass.script

# boundary_region has no attribute table, so rasterize the area using a constant value.
# Temporarily set the region to the vector extent at a 30 m resolution, then restore.
with grass.script.RegionManager():
    tools.g_region(vector="boundary_region", res="30")
    tools.v_to_rast(
        input="boundary_region",
        output="bench_region_raster",
        type="area",
        use="value",
        value=1,
    )
