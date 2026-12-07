from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="schools",
    output="bench_school_buffers",
    type="point",
    distance=500
)
