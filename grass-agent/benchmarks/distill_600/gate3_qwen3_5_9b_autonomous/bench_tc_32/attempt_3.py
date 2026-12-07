from grass.tools import Tools
import grass.script
with grass.script.RegionManager():
    tools = Tools()
    tools.g_region(raster="elevation", res=10)
tools.r_slope_aspect(elevation="elevation", slope="bench_slope")
steep_mask = "bench_steep_mask"
tools.r_mapcalc(expression=f"bench_steep_mask = if(bench_slope > 15, 1, 0)")
tools.v_dissolve_polygons(input=steep_mask, output="bench_steep")
