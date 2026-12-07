from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="census,distill_census_fractal")

tools.v_db_addcolumn(
    map="distill_census_fractal",
    columns="fd_index double precision",
)

tools.v_to_db(
    map="distill_census_fractal",
    type="centroid",
    option="fd",
    columns="fd_index",
    overwrite=True,
)
