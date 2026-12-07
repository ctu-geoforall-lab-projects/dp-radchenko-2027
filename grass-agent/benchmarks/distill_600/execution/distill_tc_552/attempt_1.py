from grass.tools import Tools

tools = Tools()

# Create a 250 m buffer around the schools points.
# v.buffer fuses (dissolves) overlapping buffers by default.
tools.v_buffer(
    input="schools",
    output="distill_schools_buf_250m",
    type="point",
    distance=250,
)

# Clip the streets lines to the dissolved school buffer polygon.
tools.v_clip(
    input="streets",
    clip="distill_schools_buf_250m",
    output="distill_streets_in_school250m",
)
