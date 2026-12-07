from grass.tools import Tools
tools = Tools()

# Create 120 m buffer around the major roads lines
tools.v_buffer(
    input="roadsmajor",
    type="line",
    distance=120,
    output="distill_roadsmajor_buf120m_mask",
)

# Subtract the road buffer polygons from the zipcode polygons
tools.v_overlay(
    ainput="zipcodes",
    atype="area",
    binput="distill_roadsmajor_buf120m_mask",
    btype="area",
    operator="not",
    output="distill_zipcodes_erased_roads120m",
)
