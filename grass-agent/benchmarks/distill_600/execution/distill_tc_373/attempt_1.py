from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="roadsmajor",
    type="line",
    distance=100,
    output="distill_roadsmajor_buf100m_erase",
    overwrite=True,
)

tools.v_overlay(
    ainput="census",
    atype="area",
    binput="distill_roadsmajor_buf100m_erase",
    btype="area",
    operator="not",
    output="distill_census_minus_roads100m",
    overwrite=True,
)
