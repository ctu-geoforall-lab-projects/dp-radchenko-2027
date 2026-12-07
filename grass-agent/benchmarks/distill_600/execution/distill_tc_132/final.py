from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="firestations",
    type="point",
    distance=150,
    output="distill_firestations_buf150m",
)
