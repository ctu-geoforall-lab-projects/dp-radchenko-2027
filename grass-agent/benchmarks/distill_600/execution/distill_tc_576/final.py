from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="railroads",
    output="railroads_buf120m_tmp",
    type="line",
    distance=120,
)

tools.v_dissolve(
    input="railroads_buf120m_tmp",
    output="distill_railroads_buf120m_zone",
)
