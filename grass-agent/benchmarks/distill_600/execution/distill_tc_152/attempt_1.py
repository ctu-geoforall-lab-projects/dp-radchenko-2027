from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="hospitals",
    type="point",
    output="distill_hospitals_buf250m_zone",
    distance=250,
)

tools.v_clip(
    input="streets",
    clip="distill_hospitals_buf250m_zone",
    output="distill_streets_within_hosp250m",
)
