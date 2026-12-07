from grass.tools import Tools
tools = Tools()

# Rasterize the boundary_region vector polygons to a 30-meter raster named bench_region_raster
with grass.script.RegionManager():
    tools.g_region(res=30)
    tools.v_to_rast(
        input="boundary_region",
        output="bench_region_raster",
        use="cat",
        type="area"
    )
