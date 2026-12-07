from grass.tools import Tools

tools = Tools()

# Stream network is a line (1D feature) vector map; v.buffer fuses/merges
# stream segments into continuous areas by default, which is exactly what we want.
tools.v_buffer(
    input="streams",
    output="bench_streams_buffer",
    type="line",
    distance=200,
)
