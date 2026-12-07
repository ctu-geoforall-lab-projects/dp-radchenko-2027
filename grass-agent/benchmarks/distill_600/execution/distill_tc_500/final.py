from grass.tools import Tools
tools = Tools()

# Create a 200 m buffer around the major roads (buffers are fused by v.buffer)
tools.v_buffer(
    input="roadsmajor",
    type="line",
    distance=200,
    output="distill_roadsmajor_buf200m_raw",
)

# Dissolve the buffer into a single (multi)polygon
tools.v_dissolve(
    input="distill_roadsmajor_buf200m_raw",
    output="distill_roadsmajor_buf200m_poly",
)

# Intersect the dissolved road buffer polygons with the geology polygons
tools.v_overlay(
    ainput="distill_roadsmajor_buf200m_poly",
    atype="area",
    binput="geology",
    btype="area",
    operator="and",
    output="distill_geol_in_roadsmajor_buf200m",
)
