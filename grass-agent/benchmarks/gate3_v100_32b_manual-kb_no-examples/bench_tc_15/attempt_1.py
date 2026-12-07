from grass.tools import Tools
tools = Tools()

# Create a copy of the geology vector map
tools.g_copy(vector="geology,bench_geology_area")

# Use v.to.db to calculate the area of each polygon in square meters and upload it to a new column named area_sqm
tools.v_to_db(map="bench_geology_area", option="area", columns="area_sqm", units="meters")
