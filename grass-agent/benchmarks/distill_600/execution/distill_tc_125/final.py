from grass.tools import Tools
tools = Tools()

buffer_map = "distill_schools_ring_200m"

tools.v_buffer(
    input="schools",
    type="point",
    distance=200,
    output=buffer_map
)

tools.v_clip(
    input="streets",
    clip=buffer_map,
    output="distill_streets_near_schools"
)
