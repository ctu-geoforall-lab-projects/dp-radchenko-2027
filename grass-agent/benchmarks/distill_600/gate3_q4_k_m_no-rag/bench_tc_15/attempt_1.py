from grass.tools import Tools

tools = Tools()

# Create a copy of the geology polygons map so that the original is not altered.
tools.g_copy(vector="geology,bench_geology_area", overwrite=True)

# Populate the area_sqm attribute with each polygon's area in square meters.
tools.v_to_db(
    map="bench_geology_area",
    option="area",
    columns="area_sqm",
    units="meters",
    type="centroid",
    overwrite=True,
)
