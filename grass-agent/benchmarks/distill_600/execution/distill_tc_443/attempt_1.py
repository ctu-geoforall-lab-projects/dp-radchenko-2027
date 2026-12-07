from grass.tools import Tools

tools = Tools()

tools.v_buffer(
    input="hospitals",
    type="point",
    distance=400,
    output="distill_hospitals_buf400m_zones",
)

tools.v_clip(
    input="streets",
    clip="distill_hospitals_buf400m_zones",
    output="distill_streets_in_hosp_buf400m",
)
