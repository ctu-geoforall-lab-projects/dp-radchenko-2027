from grass.tools import Tools
tools = Tools()
tools.g_copy_vector(input="geology", output="bench_geology_area")
import grass.script
with grass.script.RegionManager():
    tools.g_region(vector="bench_geology_area", flags="d")
tools.v_to_db(map="bench_geology_area", type="area", option="area", units="meters", columns="area_sqm")
