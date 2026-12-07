from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="roadsmajor",
    type="line",
    distance=80,
    output="roadsmajor_buf80m_raw",
)

tools.v_dissolve(
    input="roadsmajor_buf80m_raw",
    output="distill_roadsmajor_buf80m",
)

tools.v_overlay(
    ainput="geology",
    atype="area",
    binput="distill_roadsmajor_buf80m",
    btype="area",
    operator="not",
    output="distill_geology_outside_road80m",
)
