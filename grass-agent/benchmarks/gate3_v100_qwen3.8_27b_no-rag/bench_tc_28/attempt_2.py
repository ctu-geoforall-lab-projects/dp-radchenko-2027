from grass.tools import Tools
tools = Tools()

# Copy the geology polygons to bench_geology_metrics
tools.g_copy(input="vector:geology", output="vector:bench_geology_metrics")

# Populate area_sqm (area in square meters)
tools.v_to_db(map="bench_geology_metrics", column="area_sqm", option="area", units="meters")

# Populate perimeter_m (perimeter in meters)
tools.v_to_db(map="bench_geology_metrics", column="perimeter_m", option="perimeter", units="meters")
