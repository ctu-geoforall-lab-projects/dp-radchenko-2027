from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="roadsmajor",
    type="line",
    output="distill_roadsmajor_buf_120m",
    distance=120,
    overwrite=True,
)

tools.v_overlay(
    ainput="zipcodes",
    atype="area",
    binput="distill_roadsmajor_buf_120m",
    btype="area",
    operator="not",
    output="distill_zipcodes_minus_roads",
    overwrite=True,
)

tools.v_db_addcolumn(
    map="distill_zipcodes_minus_roads",
    columns="rem_area_sqm double precision",
)

tools.v_to_db(
    map="distill_zipcodes_minus_roads",
    option="area",
    columns="rem_area_sqm",
    units="meters",
    overwrite=True,
)
