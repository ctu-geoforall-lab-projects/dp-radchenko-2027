from grass.tools import Tools

tools = Tools()

tools.g_copy(vector="geology,bench_geology_metrics", overwrite=True)

tools.v_db_addcolumn(
    map="bench_geology_metrics",
    columns=["area_sqm double precision", "perimeter_m double precision"],
)

tools.v_to_db(
    map="bench_geology_metrics",
    type="boundary",
    option="area",
    columns="area_sqm",
    units="meters",
    overwrite=True,
)

tools.v_to_db(
    map="bench_geology_metrics",
    type="boundary",
    option="perimeter",
    columns="perimeter_m",
    units="meters",
    overwrite=True,
)
