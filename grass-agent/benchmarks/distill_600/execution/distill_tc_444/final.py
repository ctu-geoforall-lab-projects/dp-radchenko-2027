from grass.tools import Tools
tools = Tools()

streams_buf = "distill_streams_buf60m_corridor"
railroads_buf = "distill_railroads_buf60m_corridor"
conflict = "distill_stream_rail_conflict_60m"

tools.v_buffer(
    input="streams",
    type="line",
    output=streams_buf,
    distance=60,
    overwrite=True,
)

tools.v_buffer(
    input="railroads",
    type="line",
    output=railroads_buf,
    distance=60,
    overwrite=True,
)

tools.v_overlay(
    ainput=streams_buf,
    binput=railroads_buf,
    operator="and",
    output=conflict,
    overwrite=True,
)
