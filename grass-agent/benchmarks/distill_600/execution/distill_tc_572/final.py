from grass.tools import Tools
tools = Tools()

# Create a fused (dissolved) 150 m buffer around streams
tools.v_buffer(
    input="streams",
    output="distill_streams_buf_150m",
    type="line",
    distance=150,
)

# Clip streets lines to the stream buffer corridor
tools.v_clip(
    input="streets",
    clip="distill_streams_buf_150m",
    output="distill_streets_in_stream150m",
)
