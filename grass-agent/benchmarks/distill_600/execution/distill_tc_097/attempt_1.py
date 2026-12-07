from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="firestations",
    type="point",
    output="distill_fire_buf_250m",
    distance=250,
    overwrite=True,
)

tools.v_clip(
    input="streets",
    clip="distill_fire_buf_250m",
    output="distill_streets_near_firestations",
    overwrite=True,
)
