from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.g_region(vector="lakes")
    result = tools.r_mask(raster="lakes", output="bench_lakes_mask")
