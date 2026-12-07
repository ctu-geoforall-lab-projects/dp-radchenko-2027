from grass.tools import Tools
tools = Tools()

# Buffer streams by 90 m and dissolve
tools.v_buffer(input="streams", type="line", distance=90, output="streams_buf90m")
tools.v_dissolve(input="streams_buf90m", output="distill_streams_buf90m_poly")

# Buffer roadsmajor by 90 m and dissolve
tools.v_buffer(input="roadsmajor", type="line", distance=90, output="roadsmajor_buf90m")
tools.v_dissolve(input="roadsmajor_buf90m", output="distill_roadsmajor_buf90m_poly")

# Intersect the two dissolved buffers to find conflict zones
tools.v_overlay(
    ainput="distill_streams_buf90m_poly",
    atype="area",
    binput="distill_roadsmajor_buf90m_poly",
    btype="area",
    operator="and",
    output="distill_stream_roadmajor_conflict_90m",
)
