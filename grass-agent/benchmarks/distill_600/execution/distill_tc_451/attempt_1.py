from grass.tools import Tools
tools = Tools()

# Buffer around railroad lines; v.buffer fuses/merges overlapping buffers by default
tools.v_buffer(
    input="railroads",
    output="distill_railroads_buf50m_dissolved",
    type="line",
    distance=50,
)

# Buffer preserving individual overlapping features and transferring attributes (-t)
tools.v_buffer(
    input="railroads",
    output="distill_railroads_buf50m_undissolved",
    type="line",
    distance=50,
    flags="t",
)
