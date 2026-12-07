from grass.tools import Tools
import grass.script

tools = Tools()

# Rasterize the boundary_region polygon to a 30 m resolution raster.
# boundary_region has no attribute table, so use a constant cell value.
with grass.script.RegionManager():
    tools.g_region(vector="boundary_region", res=30, flags="a")
    tools.v_to_rast(
        input="boundary_region",
        type="area",
        use="value",
        value=1,
        output="bench_region_raster",
        overwrite=True,
    )
