from grass.tools import Tools
tools = Tools()

# Create a copy of the geology polygons
tools.g_copy_vector(map="geology", output="bench_geology_metrics")

# Add area_sqm column and calculate area in square meters
tools.v_to_db(map="bench_geology_metrics", type="area", option="area", columns="area_sqm", units="meters")

# Add perimeter_m column and calculate perimeter in meters
tools.v_to_db(map="bench_geology_metrics", type="area", option="perimeter", columns="perimeter_m", units="meters")
