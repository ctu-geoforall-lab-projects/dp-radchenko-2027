from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_slope_aspect(elevation="elevation", aspect="aspect")

tools.r_mapcalc(expression="bench_north_facing = if(aspect >= 315 && aspect <= 45, 1, 0)")
