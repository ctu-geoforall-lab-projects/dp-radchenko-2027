from grass.tools import Tools
tools = Tools()

# Create 180 m buffers around hospitals (buffer fuses overlapping geometries)
tools.v_buffer(
    input="hospitals",
    type="point",
    distance=180,
    output="hospitals_buf_180m_tmp",
)

# Dissolve the buffered zones into a single merged result
tools.v_dissolve(
    input="hospitals_buf_180m_tmp",
    output="distill_hospitals_buf_180m",
)
