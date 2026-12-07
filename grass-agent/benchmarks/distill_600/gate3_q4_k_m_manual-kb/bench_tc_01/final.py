from grass.tools import Tools

tools = Tools()

# Create a 200 m buffer around the stream network (areas).
# streams is a line vector map; v.buffer fuses the geometries of buffers by default.
tools.v_buffer(
    input="streams",
    output="bench_streams_buffer",
    type="line",
    distance=200,
)
