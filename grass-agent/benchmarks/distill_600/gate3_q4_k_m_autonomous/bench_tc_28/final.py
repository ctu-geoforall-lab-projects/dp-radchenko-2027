from grass.tools import Tools

tools = Tools()

# Copy the geology polygons to a new working map so the original is not altered.
tools.g_copy(vector="geology,bench_geology_metrics", overwrite=True)

# Populate area_sqm and perimeter_m attributes on the copied polygons.
tools.v_to_db(
    map="bench_geology_metrics",
    option="area",
    columns="area_sqm",
    units="meters",
    type="centroid",
    overwrite=True,
)
tools.v_to_db(
    map="bench_geology_metrics",
    option="perimeter",
    columns="perimeter_m",
    units="meters",
    type="centroid",
    overwrite=True,
)
