from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="streams",
    type="line",
    output="distill_streams_buf_90m",
    distance=90,
    overwrite=True,
)

tools.v_overlay(
    ainput="census",
    atype="area",
    binput="distill_streams_buf_90m",
    btype="area",
    operator="not",
    output="distill_census_no_riparian",
    overwrite=True,
)

tools.v_db_addcolumn(
    map="distill_census_no_riparian",
    columns="net_area_sqm double precision",
)

tools.v_to_db(
    map="distill_census_no_riparian",
    option="area",
    columns="net_area_sqm",
    units="meters",
    overwrite=True,
)
