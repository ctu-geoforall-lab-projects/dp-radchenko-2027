from grass.tools import Tools

tools = Tools()

# Work on a map copy so that the original geology map is not altered.
tools.g_copy(vector="geology,bench_geology_metrics")

# Populate area_sqm and perimeter_m attributes with each polygon's area (meters)
# and perimeter (meters), respectively. The -c flag ensures that only
# centroids with unique category values are reported.
tools.v_to_db(
    map="bench_geology_metrics",
    type="boundary",
    option="area",
    columns="area_sqm",
    units="meters",
    flags="c",
)

tools.v_to_db(
    map="bench_geology_metrics",
    type="boundary",
    option="perimeter",
    columns="perimeter_m",
    units="meters",
    flags="c",
)
