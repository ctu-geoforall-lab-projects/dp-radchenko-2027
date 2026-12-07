from grass.tools import Tools
tools = Tools()

# Create a copy of the geology polygons
tools.g_copy(vector="geology,bench_geology_area")

# Populate the area_sqm attribute on the copy of the geology polygons
tools.v_to_db(map="bench_geology_area", type="boundary", option="area", columns="area_sqm", units="meters")
