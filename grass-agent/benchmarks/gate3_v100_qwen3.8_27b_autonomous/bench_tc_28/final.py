from grass.tools import Tools
tools = Tools()

# Copy geology polygons to bench_geology_metrics
tools.v_extract(input="geology", output="bench_geology_metrics", type="area")

# Populate area_sqm with area in square meters
tools.v_to_db(map="bench_geology_metrics", option="area", columns="area_sqm", type="centroid", units="meters")

# Populate perimeter_m with perimeter in meters
tools.v_to_db(map="bench_geology_metrics", option="perimeter", columns="perimeter_m", type="centroid", units="meters")
