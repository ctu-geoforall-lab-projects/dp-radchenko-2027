from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="streams",
    type="line",
    output="distill_streams_buf_80m_corridor",
    distance=80,
)

tools.v_buffer(
    input="roadsmajor",
    type="line",
    output="distill_roadsmajor_buf_80m_corridor",
    distance=80,
)

tools.v_overlay(
    ainput="distill_streams_buf_80m_corridor",
    atype="area",
    binput="distill_roadsmajor_buf_80m_corridor",
    btype="area",
    operator="and",
    output="distill_stream_roadmajor_overlap_80m",
)
