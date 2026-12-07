from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="roadsmajor",
    type="line",
    output="distill_roadsmajor_buf150",
    distance=150,
)

tools.v_overlay(
    ainput="distill_roadsmajor_buf150",
    atype="area",
    binput="geology",
    btype="area",
    operator="and",
    output="distill_road_geology_intersect",
)
