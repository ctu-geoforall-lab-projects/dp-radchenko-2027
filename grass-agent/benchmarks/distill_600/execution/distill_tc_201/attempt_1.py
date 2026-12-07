from grass.tools import Tools
tools = Tools()

tools.v_select(
    ainput="zipcodes",
    atype="area",
    binput="railroads",
    btype="line",
    operator="intersects",
    output="distill_zipcodes_with_railroads",
)

tools.v_extract(
    input="distill_zipcodes_with_railroads",
    layer="-1",
    type="boundary",
    output="distill_zipcodes_rail_boundaries",
)
