from grass.tools import Tools

tools = Tools()

# streams@PERMANENT is a line (8554 lines) vector map with a single category column 'cat'.
# v.buffer fuses geometries by default, so the resulting buffer areas are merged into a single output map.
tools.v_buffer(
    input="streams",
    type="line",
    distance=200,
    output="bench_streams_buffer",
)
