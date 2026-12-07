from grass.tools import Tools
tools = Tools()

# Copy the geology vector map to a new map
tools.v_copy(to="bench_geology_metrics", from_="geology")

# Add the area and perimeter as new columns to the vector map
tools.v_db_addcolumn(map="bench_geology_metrics", columns="area_sqm DOUBLE, perimeter_m DOUBLE")

# Calculate area and perimeter using v.to.db
tools.v_to_db(map="bench_geology_metrics", option="area", columns="area_sqm", type="area")
tools.v_to_db(map="bench_geology_metrics", option="perimeter", columns="perimeter_m", type="boundary")

# Verify the updated vector map
updated_geology_info = tools.v_info(map="bench_geology_metrics")
print(updated_geology_info)
