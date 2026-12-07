from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="railroads",
    type="line",
    output="distill_railroads_corridor_150m",
    distance=150
)

tools.v_overlay(
    ainput="census",
    atype="area",
    binput="distill_railroads_corridor_150m",
    btype="area",
    operator="not",
    output="distill_census_minus_rail150m"
)
