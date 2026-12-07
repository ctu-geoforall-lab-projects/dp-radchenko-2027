from grass.tools import Tools
tools = Tools()

# Step 1: Copy the geology polygons to bench_geology_metrics
tools.g_copy_vector(map="geology", output="bench_geology_metrics")

# Step 2: Add area_sqm attribute and populate with area in square meters
tools.v_to_db(map="bench_geology_metrics", option="area", columns="area_sqm", units="meters")

# Step 3: Add perimeter_m attribute and populate with perimeter in meters
tools.v_to_db(map="bench_geology_metrics", option="perimeter", columns="perimeter_m", units="meters")
