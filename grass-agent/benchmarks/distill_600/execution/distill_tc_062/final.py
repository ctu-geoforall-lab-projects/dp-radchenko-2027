from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="hospitals",
    type="point",
    output="distill_hospitals_buf_300m",
    distance=300,
)

tools.v_overlay(
    ainput="streets",
    atype="line",
    binput="distill_hospitals_buf_300m",
    btype="area",
    operator="and",
    output="distill_streets_near_hospitals",
)
