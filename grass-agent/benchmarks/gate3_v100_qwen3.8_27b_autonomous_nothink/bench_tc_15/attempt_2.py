from grass.tools import Tools
tools = Tools()

# Copy geology vector map to bench_geology_area
tools.g_copy(vector="geology,bench_geology_area", overwrite=True)

# Add the area_sqm column (overwrite if column already exists from prior attempt)
tools.v_db_addcolumn(map="bench_geology_area", columns="area_sqm double precision", overwrite=True)

# Populate the area_sqm column with area in square meters (overwrite=True to handle existing column)
tools.v_to_db(map="bench_geology_area", layer="1", type="centroid", option="area", columns="area_sqm", units="meters", overwrite=True)
