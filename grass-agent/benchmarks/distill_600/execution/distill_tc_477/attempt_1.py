from grass.tools import Tools
tools = Tools()

# Hospitals is a point vector map (160 points). v.buffer fuses overlapping
# buffers by default, so the result is already a single dissolved zone.
tools.v_buffer(
    input="hospitals",
    output="distill_hospitals_buf400m_zone",
    type="point",
    distance=400,
    overwrite=True,
)
