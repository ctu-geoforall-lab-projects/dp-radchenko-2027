from grass.tools import Tools
tools = Tools()

# Create 120 m buffers around streams and dissolve
tools.v_buffer(input="streams", type="line", distance=120, output="distill_streams_buf120m")
tools.v_dissolve(input="distill_streams_buf120m", output="distill_streams_buf120m_poly")

# Create 120 m buffers around railroads and dissolve
tools.v_buffer(input="railroads", type="line", distance=120, output="distill_railroads_buf120m")
tools.v_dissolve(input="distill_railroads_buf120m", output="distill_railroads_buf120m_poly")

# Intersect the two dissolved buffer polygons
tools.v_overlay(
    ainput="distill_streams_buf120m_poly",
    atype="area",
    binput="distill_railroads_buf120m_poly",
    btype="area",
    operator="and",
    output="distill_stream_rail_overlap_120m",
)
