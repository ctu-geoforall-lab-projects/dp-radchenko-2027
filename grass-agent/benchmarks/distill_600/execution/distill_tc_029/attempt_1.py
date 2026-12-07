from grass.tools import Tools

tools = Tools()

# Select census polygons (areas) that intersect the streams (lines)
tools.v_select(
    ainput="census",
    atype="area",
    binput="streams",
    btype="line",
    operator="intersects",
    output="distill_census_with_streams",
)

# Add a constant grouping column so v.dissolve merges all selected areas
tools.v_db_addcolumn(
    map="distill_census_with_streams",
    columns="dissolve_id integer",
)
tools.v_db_update(
    map="distill_census_with_streams",
    column="dissolve_id",
    value="1",
)

# Dissolve adjacent polygons sharing a common boundary
tools.v_dissolve(
    input="distill_census_with_streams",
    column="dissolve_id",
    output="distill_census_streams_dissolved",
)
