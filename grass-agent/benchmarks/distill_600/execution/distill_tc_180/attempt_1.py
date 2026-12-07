from grass.tools import Tools

tools = Tools()

stream_buffer = "distill_streams_buf_120m_zone"
roads_buffer = "distill_roadsmajor_buf_120m_zone"
conflict_polys = "distill_stream_road_conflict_polys"

tools.v_buffer(
    input="streams",
    type="line",
    distance=120,
    output=stream_buffer,
    overwrite=True,
)

tools.v_buffer(
    input="roadsmajor",
    type="line",
    distance=120,
    output=roads_buffer,
    overwrite=True,
)

tools.v_overlay(
    ainput=stream_buffer,
    atype="area",
    binput=roads_buffer,
    btype="area",
    operator="and",
    output=conflict_polys,
    overwrite=True,
)
