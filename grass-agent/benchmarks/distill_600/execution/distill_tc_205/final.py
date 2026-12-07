from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="streams",
    type="line",
    output="distill_streams_corridor_100m",
    distance=100,
    overwrite=True,
)

tools.v_buffer(
    input="streets",
    type="line",
    output="distill_streets_corridor_100m",
    distance=100,
    overwrite=True,
)

tools.v_overlay(
    ainput="distill_streams_corridor_100m",
    atype="area",
    binput="distill_streets_corridor_100m",
    btype="area",
    operator="and",
    output="distill_stream_street_overlap_100m",
    overwrite=True,
)
