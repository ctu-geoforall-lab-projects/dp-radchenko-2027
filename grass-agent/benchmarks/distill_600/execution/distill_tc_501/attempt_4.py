from grass.tools import Tools

tools = Tools()

tools.g_copy(vector="census,distill_census_area_perim_ratio", overwrite=True)

tools.v_db_addcolumn(
    map="distill_census_area_perim_ratio",
    columns="area_sqm double precision,perim_m double precision,pa_ratio double precision",
)

tools.v_to_db(
    map="distill_census_area_perim_ratio",
    option="area",
    columns="area_sqm",
    units="meters",
    type="boundary",
    overwrite=True,
)

tools.v_to_db(
    map="distill_census_area_perim_ratio",
    option="perimeter",
    columns="perim_m",
    units="meters",
    type="boundary",
    overwrite=True,
)

tools.v_db_update(
    map="distill_census_area_perim_ratio",
    column="pa_ratio",
    query_column="perim_m/area_sqm",
    where="area_sqm > 0",
)
