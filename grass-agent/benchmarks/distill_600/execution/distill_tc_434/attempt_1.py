from grass.tools import Tools
tools = Tools()

# Undissolved: individual overlapping buffer polygons preserved (-t transfers categories/attributes)
tools.v_buffer(
    input="roadsmajor",
    output="distill_roadsmajor_buf80m_undissolved",
    type="line",
    distance=80,
    flags="t",
)

# Dissolved: default v.buffer fuses overlapping buffers into single (dissolved) areas
tools.v_buffer(
    input="roadsmajor",
    output="distill_roadsmajor_buf80m_dissolved",
    type="line",
    distance=80,
)
