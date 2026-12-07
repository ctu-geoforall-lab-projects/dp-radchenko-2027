from grass.tools import Tools
import grass.script

tools = Tools()
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_mapcalc(expression='bench_high_elevation = if(elevation > 150, 1, null())')
