from grass.tools import Tools
tools = Tools()

# Copy geology vector map to bench_geology_area
tools.g_copy(vector="geology,bench_geology_area")

# Add the area_sqm column
tools.v_db_addcolumn(map="bench_geology_area", columns="area_sqm double precision")

# Populate the area_sqm column with area in square meters
tools.v_to_db(map="bench_geology_area", layer="1", type="centroid", option="area", columns="area_sqm")
