from grass.tools import Tools
tools = Tools()

# Create a copy of the geology polygons
tools.g_copy_vector(input="geology", output="bench_geology_area")

# Use v.to.db to calculate the area of each polygon in square meters and store it in the attribute table
tools.v_to_db(map="bench_geology_area", type="area", option="area", columns="area_sqm", units="meters")
