from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="geology,bench_geology_metrics")

tools.v_to_db(
    map="bench_geology_metrics",
    type="centroid",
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
