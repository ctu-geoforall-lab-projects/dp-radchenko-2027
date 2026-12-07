from grass.tools import Tools
tools = Tools()

# Stream network is a line vector map (8554 primitives, no areas).
tools.v_buffer(
    input="streams",
    type="line",
    output="bench_streams_buffer",
    distance=200,
)
