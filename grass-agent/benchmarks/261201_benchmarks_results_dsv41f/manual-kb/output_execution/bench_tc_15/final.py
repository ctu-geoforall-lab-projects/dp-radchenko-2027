from grass.tools import Tools

tools = Tools()

tools.g_copy(vector="geology,bench_geology_area", overwrite=True)

tools.v_db_addcolumn(
    map="bench_geology_area",
    columns="area_sqm double precision",
    overwrite=True,
)

tools.v_to_db(
    map="bench_geology_area",
    type="centroid",
    option="area",
    columns="area_sqm",
    units="meters",
    overwrite=True,
)
