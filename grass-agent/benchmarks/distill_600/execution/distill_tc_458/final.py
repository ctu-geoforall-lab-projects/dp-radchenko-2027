from grass.tools import Tools

tools = Tools()

tools.v_select(
    ainput="zipcodes",
    atype="area",
    binput="roadsmajor",
    btype="line",
    operator="intersects",
    output="distill_zipcodes_intersecting_roadsmajor",
)
