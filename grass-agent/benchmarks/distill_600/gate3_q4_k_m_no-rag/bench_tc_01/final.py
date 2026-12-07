from grass.tools import Tools

tools = Tools()

# Stream network (streams) is a line (1D) feature set; v.buffer fuses lines into
# a single fused buffer area, so streams are correctly converted to areas here.
tools.v_buffer(
    input="streams",
    output="bench_streams_buffer",
    type="line",
    distance=200,
)
