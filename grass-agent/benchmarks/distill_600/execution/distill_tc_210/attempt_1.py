from grass.tools import Tools
tools = Tools()

tools.v_select(
    ainput="census",
    atype="area",
    binput="streams",
    btype="line",
    operator="intersects",
    output="distill_census_touching_streams",
)
