from grass.tools import Tools

tools = Tools()

# Buffer the hospital points by 150 m (v.buffer fuses overlapping buffers)
tools.v_buffer(
    input="hospitals",
    type="point",
    distance=150,
    output="hospitals_buf_150m_step",
)

# Dissolve the buffered polygons into a single (multi)polygon
tools.v_dissolve(
    input="hospitals_buf_150m_step",
    output="distill_hospitals_buf_150m",
)
