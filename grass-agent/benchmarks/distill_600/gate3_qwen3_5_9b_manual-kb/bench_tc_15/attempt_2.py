from grass.tools import Tools
import grass.script
tools = Tools()

with grass.script.RegionManager():
    tools.g_region(vector="geology")

tools.v_copy(map="geology", output="bench_geology_area", overwrite=True)

tools.v_to_db(map="bench_geology_area", layer="1", type="centroid", option="area", columns="area_sqm", units="meters", flags={"print": True}, quiet=True, superquiet=None, verbose=None, query_layer=None, query_column=None, separator=None, format=None)
