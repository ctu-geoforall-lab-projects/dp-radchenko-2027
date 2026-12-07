from grass.tools import Tools
tools = Tools()
import grass.script

tools.r_slope_aspect(elevation="elevation", slope="slope")
with grass.script.RegionManager():
    tools.g_region(raster="slope", res=10)
    tools.r_mapcalc(expression="steep_areas = if(slope > 15, 1, null())")
tools.r_to_vect(input="steep_areas", output="bench_steep", type="area", flags="v")
tools.g_rename(raster="slope,slope@PERMANENT,bench_steep_slope")
