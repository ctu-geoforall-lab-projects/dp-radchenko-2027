from grass.tools import Tools

tools = Tools()

# Work on a map copy so that the original geology map is not altered.
tools.g_copy(vector="geology,bench_geology_metrics")

# Populate area_sqm (map units are meters) and perimeter_m attributes on the
# bench_geology_metrics polygons with each polygon's area and perimeter.
tools.v_to_db(
    map="bench_geology_metrics",
    type="boundary",
    option="area",
    columns="area_sqm",
    units="meters",
)
tools.v_to_db(
    map="bench_geology_metrics",
    type="boundary",
    option="perimeter",
    columns="perimeter_m",
    units="meters",
)
