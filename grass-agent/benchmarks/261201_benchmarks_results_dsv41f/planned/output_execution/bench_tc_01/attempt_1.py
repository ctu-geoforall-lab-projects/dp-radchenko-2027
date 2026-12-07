from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="streams",
    type="line",
    distance=200,
    output="bench_streams_buffer",
)
