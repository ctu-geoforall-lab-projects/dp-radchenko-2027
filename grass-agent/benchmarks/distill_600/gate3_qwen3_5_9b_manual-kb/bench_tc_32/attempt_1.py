from grass.tools import Tools
tools = Tools()
import grass.script
slope_raster = "bench_steep_slope"
steep_polygons = "bench_steep"

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_slope_aspect(elevation="elevation", slope=slope_raster, format="degrees")

reclass_rules_file = "/tmp/reclass_rules.txt"
with open(reclass_rules_file, "w") as f:
    f.write("0 thru 14 = 0\n* = *\n")

steep_reclass = "bench_steep_temp"
tools.r_reclass(input=slope_raster, output=steep_reclass, rules=reclass_rules_file)

tools.r_to_vect(input=steep_reclass, output=steep_polygons, type="area")
