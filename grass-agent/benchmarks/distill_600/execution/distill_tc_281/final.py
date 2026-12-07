from grass.tools import Tools

tools = Tools()

tools.v_patch(
    input=["roadsmajor", "railroads"],
    output="distill_major_transport_lines",
)

tools.v_buffer(
    input="distill_major_transport_lines",
    type="line",
    distance=50,
    output="distill_major_transport_corridor_50m",
)
