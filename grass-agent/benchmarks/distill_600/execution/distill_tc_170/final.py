from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="firestations",
    output="distill_firestations_buf_200m",
    type="point",
    distance=200,
)

tools.v_clip(
    input="streets",
    clip="distill_firestations_buf_200m",
    output="distill_streets_within_fire200m",
)
