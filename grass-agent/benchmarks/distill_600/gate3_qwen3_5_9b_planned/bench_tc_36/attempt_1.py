from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
aspect_map = "aspect"
tools.r_slope_aspect(elevation="elevation", aspect=aspect_map)
bench_north_facing = "bench_north_facing"
tools.r_mapcalc(expression=f"bench_north_facing = if(aspect >= 315, 1, if(aspect < 45, 1, 0))")
