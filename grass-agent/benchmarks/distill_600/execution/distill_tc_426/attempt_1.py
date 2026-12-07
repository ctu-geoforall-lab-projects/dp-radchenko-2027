from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="firestations",
    type="point",
    output="distill_firestations_buf300m_zones",
    distance=300,
)

tools.v_clip(
    input="streets",
    clip="distill_firestations_buf300m_zones",
    output="distill_streets_inside_fire300m",
)
