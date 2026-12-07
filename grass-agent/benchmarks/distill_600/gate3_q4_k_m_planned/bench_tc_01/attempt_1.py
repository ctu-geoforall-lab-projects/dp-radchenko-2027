from grass.tools import Tools

tools = Tools()

# Create a 200-meter buffer around the stream network (lines)
tools.v_buffer(
    input="streams",
    type="line",
    distance=200,
    output="bench_streams_buffer",
)
