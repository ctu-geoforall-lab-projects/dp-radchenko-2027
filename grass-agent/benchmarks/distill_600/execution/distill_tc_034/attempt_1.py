from grass.tools import Tools

tools = Tools()

tools.v_buffer(
    input="schools",
    type="point",
    distance=200,
    output="distill_schools_buf_200m",
)
