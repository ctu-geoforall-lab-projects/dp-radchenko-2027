from grass.tools import Tools
tools = Tools()
import grass.script as gs

tools.v_buffer(
    input="streams",
    output="distill_streams_buf_100m",
    type="line",
    distance=100,
    overwrite=True,
)

tools.v_overlay(
    ainput="zipcodes",
    atype="area",
    binput="distill_streams_buf_100m",
    btype="area",
    operator="not",
    output="distill_zipcodes_no_riparian",
    overwrite=True,
)

info = gs.parse_command(
    "v.info",
    map="distill_zipcodes_no_riparian",
    flags="c",
    format="json",
)
if "rem_area_sqm" not in str(info):
    tools.v_db_addcolumn(
        map="distill_zipcodes_no_riparian",
        columns="rem_area_sqm double precision",
    )

tools.v_to_db(
    map="distill_zipcodes_no_riparian",
    type="centroid",
    option="area",
    columns="rem_area_sqm",
    units="meters",
    overwrite=True,
)
