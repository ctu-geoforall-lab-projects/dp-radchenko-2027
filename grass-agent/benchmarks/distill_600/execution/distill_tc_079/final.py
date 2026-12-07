from grass.tools import Tools
tools = Tools()

tools.v_select(
    ainput="zipcodes",
    atype="area",
    binput="geology",
    btype="area",
    operator="overlap",
    output="distill_zipcodes_touching_geol",
)
