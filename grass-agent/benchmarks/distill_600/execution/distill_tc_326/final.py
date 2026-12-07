from grass.tools import Tools

tools = Tools()

# Raw 80 m buffer around railroads lines, keeping individual buffer parts
# (categories/attributes transferred, overlapping buffers NOT fused)
tools.v_buffer(
    input="railroads",
    output="distill_railroads_buf80m_raw",
    type="line",
    distance=80,
    flags="t",
    overwrite=True,
)

# Intermediate fused buffer
tools.v_buffer(
    input="railroads",
    output="railroads_buf80m_tmp",
    type="line",
    distance=80,
    overwrite=True,
)

# Dissolve the buffered geometry into a single merged area map
tools.v_dissolve(
    input="railroads_buf80m_tmp",
    output="distill_railroads_buf80m_dissolved",
    layer="1",
    overwrite=True,
)
