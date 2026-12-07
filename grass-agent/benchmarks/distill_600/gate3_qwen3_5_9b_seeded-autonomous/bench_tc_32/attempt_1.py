from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    slope_map = "bench_slope_degrees"
    tools.r_slope_aspect(elevation="elevation", slope=slope_map, format="degrees", zscale=1.0)
    steep_reclass_input = slope_map
    steep_output = "bench_steep_slope"
    rules_file_name = f"/tmp/reclass_rules.txt"
    with open(rules_file_name, 'w') as f:
        f.write("0 thru 15 = 0\n")
        f.write("16 thru * = 1\n")
    tools.r_reclass(input=steep_reclass_input, output=steep_output, rules=rules_file_name)
    steep_vector_output = "bench_steep"
    tools.r_to_vect(input=steep_output, output=steep_vector_output, type="area", column="category")
