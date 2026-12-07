from grass.tools import Tools
tools = Tools()

tools.r_to_vect(
    input="lakes",
    output="distill_lakes_as_polys",
    type="area",
)

tools.v_buffer(
    input="distill_lakes_as_polys",
    output="distill_lakes_shore_buffer_100m",
    type="area",
    distance=100,
)
