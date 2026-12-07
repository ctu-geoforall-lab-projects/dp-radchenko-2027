from grass.tools import Tools
tools = Tools()

# Buffer the major roads lines by 150 m. v.buffer fuses (dissolves) the
# resulting geometries by default, so the output is a single dissolved
# buffer zone polygon layer.
tools.v_buffer(
    input="roadsmajor",
    type="line",
    distance=150,
    output="distill_roadsmajor_buf150m",
    overwrite=True,
)
