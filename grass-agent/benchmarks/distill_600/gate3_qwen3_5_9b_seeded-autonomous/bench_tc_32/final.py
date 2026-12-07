from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    slope_map = "bench_slope_degrees"
    rules_text = "16 thru 90 = 1\n* = *"
    steep_output = "bench_steep_slope"
    tools.r_slope_aspect(elevation="elevation", slope=slope_map, format="degrees")
    temp_file_path = "/tmp/slope_reclass_rules.txt"
    with open(temp_file_path, 'w') as f:
        f.write(rules_text)
    tools.r_reclass(input=slope_map, output=steep_output, rules=temp_file_path)
    steep_vector_output = "bench_steep"
    tools.r_to_vect(input=steep_output, output=steep_vector_output, type="area", column="category")
