from grass.tools import Tools

tools = Tools()

# Create a working copy of the geology polygons map
tools.g_copy(vector="geology,bench_geology_metrics", overwrite=True)

# Populate the area_sqm and perimeter_m attributes with each polygon's area and perimeter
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
