from grass.tools import Tools
tools = Tools()

# Copy the geology vector map to bench_geology_area
tools.g_copy(vector="geology,bench_geology_area")

# Populate the area_sqm column with each polygon's area in square meters
tools.v_to_db(
    map="bench_geology_area",
    option="area",
    columns="area_sqm",
    units="meters",
    type="centroid"
)
