from grass.tools import Tools
tools = Tools()

# Create a copy of the geology polygons
tools.v_copy(input="geology", output="bench_geology_area")

# Calculate the area of each polygon in square meters
tools.v_to_db(input="bench_geology_area", layer=1, option="area", column="area_sqm")
