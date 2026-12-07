from grass.tools import Tools

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(vector="lakes")
    tools.r_mask(raster="lakes", output="bench_lakes_mask")
