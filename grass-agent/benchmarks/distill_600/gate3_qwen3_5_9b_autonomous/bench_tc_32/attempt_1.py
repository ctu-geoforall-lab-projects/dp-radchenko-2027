from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=10)
tools.r_slope_aspect(elevation="elevation", slope="bench_slope", aspect="ccw_aspect", format="degrees")
r_recode_rules_file = "rules_temp"
open(r_recode_rules_file, "w").write("0:15:0:0\n16:90:1:1")
tools.r_recode(input="bench_slope", output="bench_steep_slope", rules=r_recode_rules_file)
tools.v_build_polygons(input=f"{r_recode_rules_file}", category_field="category", out="bench_steep", overwrite=True)
