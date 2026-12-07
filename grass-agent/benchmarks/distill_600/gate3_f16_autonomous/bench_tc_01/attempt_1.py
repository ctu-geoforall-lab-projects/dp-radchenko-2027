from grass.tools import Tools

tools = Tools()

# Buffer the stream network (line features) by 200 meters.
# streams is a vector line map (1654 lines).
tools.v_buffer(
    input="streams",
    type="line",
    distance=200,
    output="bench_streams_buffer",
)
