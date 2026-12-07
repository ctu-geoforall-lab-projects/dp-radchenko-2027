from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="firestations",
    output="distill_firestations_buf_150m",
    type="point",
    distance=150,
)
