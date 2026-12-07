from grass.tools import Tools
tools = Tools()

tools.v_select(
    ainput="schools",
    atype="point",
    binput="zipcodes",
    btype="area",
    operator="within",
    output="distill_schools_in_zipcodes",
)
