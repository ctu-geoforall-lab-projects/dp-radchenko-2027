from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="census,distill_census_perimeter_fd", overwrite=True)

tools.v_db_addcolumn(
    map="distill_census_perimeter_fd",
    columns="perim_km double precision,fractal_d double precision",
)

tools.v_to_db(
    map="distill_census_perimeter_fd",
    option="perimeter",
    columns="perim_km",
    units="kilometers",
    overwrite=True,
)

tools.v_to_db(
    map="distill_census_perimeter_fd",
    option="fd",
    columns="fractal_d",
    overwrite=True,
)
