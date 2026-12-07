from grass.tools import Tools
tools = Tools()

# Copy the geology polygons to a new map using g.copy (v.copy not in knowledge base).
tools.g_copy(vector="geology,bench_geology_area")

# Populate area_sqm with each polygon's area in square meters.
tools.v_to_db(
    map="bench_geology_area",
    option="area",
    columns="area_sqm",
    units="meters",
    type="centroid",
)
