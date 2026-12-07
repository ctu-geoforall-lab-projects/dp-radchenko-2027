from grass.tools import Tools
tools = Tools()

# Create 200-meter buffer around stream network, writing only area features to bench_streams_buffer
tools.v_buffer(
    input="streams",
    layer="-1",
    type="line",
    distance=200.0,
    output="bench_streams_buffer"
)
