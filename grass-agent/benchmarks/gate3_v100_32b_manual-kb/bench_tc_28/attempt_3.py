from grass.tools import Tools
tools = Tools()

# Create a copy of the geology polygons
tools.g_copy(vector="geology,bench_geology_metrics")

# Add area_sqm column and calculate area in square meters
tools.v_to_db(map="bench_geology_metrics", type="centroid", option="area", columns="area_sqm", units="meters")

# Add perimeter_m column and calculate perimeter in meters
tools.v_to_db(map="bench_geology_metrics", type="boundary", option="perimeter", columns="perimeter_m", units="meters")
