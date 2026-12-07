from grass.tools import Tools
tools = Tools()

slope = tools.r_slope_aspect(elevation="elevation", aspect=None, slope=None, format="degrees")
aspect = "ccw_aspect"

import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
bench_north_facing = tools.r_mapcalc(expression="if(ccw_aspect >= 315 or ccw_aspect < 45, 1, 0)")
