from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
slope_result = tools.r_slope_aspect(elevation="elevation", output="bench_slope", aspect="bench_aspect")
