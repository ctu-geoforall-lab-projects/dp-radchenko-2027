from grass.tools import Tools
tools = Tools()

with grass.script.RegionManager():
    tools.g_region(resolution=30)

tools.v_to_rast(input="boundary_region", output="bench_region_raster", use="value", value=1)
