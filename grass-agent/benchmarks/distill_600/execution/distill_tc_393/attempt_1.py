from grass.tools import Tools
tools = Tools()

# Dissolved 60-meter buffer around railroads (default: geometries fused)
tools.v_buffer(
    input="railroads",
    output="distill_railroads_buf60m_dissolved",
    type="line",
    distance=60,
)

# Raw 60-meter buffer preserving individual overlapping feature buffers (-t transfers categories, cutting overlapping buffers)
tools.v_buffer(
    input="railroads",
    output="distill_railroads_buf60m_raw",
    type="line",
    distance=60,
    flags="t",
)

# Clean topology of the undissolved buffer by breaking polygons at intersections
tools.v_clean(
    input="distill_railroads_buf60m_raw",
    output="distill_railroads_buf60m_cleaned",
    type="area",
    tool="break",
)
