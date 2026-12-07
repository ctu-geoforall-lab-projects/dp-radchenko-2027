from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="points_of_interest",
    output="distill_poi_buffer_400m",
    type="point",
    distance=400,
)
