from grass.tools import Tools
tools = Tools()

# Copy the geology vector map to a new map
tools.g_copy(vector="geology,bench_geology_metrics")

# Calculate area and perimeter for each polygon and update the attribute table
tools.v_to_db(map="bench_geology_metrics", type="boundary", option="area", columns="area_sqm", units="square_meters")
tools.v_to_db(map="bench_geology_metrics", type="boundary", option="perimeter", columns="perimeter_m", units="meters")
