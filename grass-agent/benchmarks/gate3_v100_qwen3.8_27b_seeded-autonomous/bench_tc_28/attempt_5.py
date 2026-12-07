from grass.tools import Tools
tools = Tools()

# Copy geology vector to bench_geology_metrics
tools.g_copy(vector="geology", destination="bench_geology_metrics")

# Populate area_sqm with polygon area in square meters
tools.v_to_db(
    map="bench_geology_metrics",
    type="centroid",
    option="area",
    columns="area_sqm",
    units="meters"
)

# Populate perimeter_m with polygon perimeter in meters
tools.v_to_db(
    map="bench_geology_metrics",
    type="centroid",
    option="perimeter",
    columns="perimeter_m",
    units="meters"
)
