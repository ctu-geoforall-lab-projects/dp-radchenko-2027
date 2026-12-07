from grass.tools import Tools
tools = Tools()

# Create a 200-meter buffer around the stream network (line features)
tools.v_buffer(
    input="streams",
    output="bench_streams_buffer",
    type="line",
    distance=200
)
