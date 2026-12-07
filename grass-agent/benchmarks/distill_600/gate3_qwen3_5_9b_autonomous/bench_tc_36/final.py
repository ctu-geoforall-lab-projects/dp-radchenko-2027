from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")

aspect_output = tools.r_slope_aspect(elevation="elevation", aspect="ccw_aspect", slope="dummy_slope")

bench_north_facing = tools.r_mapcalc(expression="if(ccw_aspect >= 315, 1, if(ccw_aspect < 45, 1, 0))")
