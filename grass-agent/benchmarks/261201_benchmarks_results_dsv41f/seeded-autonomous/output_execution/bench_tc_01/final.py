from grass.tools import Tools
tools = Tools()

# Create a 200 m buffer around the stream network (streams is a line vector map)
tools.v_buffer(
    input="streams",
    type="line",
    output="bench_streams_buffer",
    distance=200,
)
