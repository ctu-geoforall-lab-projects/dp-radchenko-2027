from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
slope_result = tools.r_slope_aspect(elevation="elevation", slope="bench_slope", aspect="bench_aspect")
