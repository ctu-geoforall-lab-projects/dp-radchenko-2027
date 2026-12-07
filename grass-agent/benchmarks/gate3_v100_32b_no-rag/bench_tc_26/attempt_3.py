from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=10)

tools.r_slope_aspect(elevation="elevation", slope="bench_slope", aspect="bench_aspect")

tools.r_mapcalc(expression="bench_streams_raster = if(bench_slope > 20, 1, null())")
