from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="firestations",
    type="point",
    output="distill_fire_buf_100m",
    distance=100,
)

tools.v_clip(
    input="streets",
    clip="distill_fire_buf_100m",
    output="distill_streets_in_fire_buf100m",
)
