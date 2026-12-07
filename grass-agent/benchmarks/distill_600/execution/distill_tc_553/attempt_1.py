from grass.tools import Tools
tools = Tools()

# Create a 100 m buffer around the major roads (lines)
tools.v_buffer(
    input="roadsmajor",
    type="line",
    distance=100,
    output="roadsmajor_buf_100m_tmp",
)

# Dissolve the buffer into a single (multi)part geometry
tools.v_dissolve(
    input="roadsmajor_buf_100m_tmp",
    output="distill_roadsmajor_buf_100m",
)

# Erase the dissolved buffer corridor from the census polygons
tools.v_overlay(
    ainput="census",
    atype="area",
    binput="distill_roadsmajor_buf_100m",
    btype="area",
    operator="not",
    output="distill_census_minus_major100m",
)
