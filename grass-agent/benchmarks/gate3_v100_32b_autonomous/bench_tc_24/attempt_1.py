from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="lakes")
tools.r_mapcalc(expression="bench_lakes_mask = if(lakes == 1, 1, 0)")
