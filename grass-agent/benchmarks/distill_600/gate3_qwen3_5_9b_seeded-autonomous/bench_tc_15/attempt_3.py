from grass.tools import Tools
tools = Tools()
with tools.g_temp_region():
    tools.g_copy(vector="geology", output="bench_geology_area", overwrite=True)
    tools.v_to_db(map="bench_geology_area", layer="1", type="centroid", option="area", columns="area_sqm", units="meters", overwrite=True)
