from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="schools",
    output="distill_schools_buf_150m",
    type="point",
    distance=150,
)

tools.v_overlay(
    ainput="census",
    atype="area",
    binput="distill_schools_buf_150m",
    btype="area",
    operator="not",
    output="distill_census_outside_schools150m",
)
