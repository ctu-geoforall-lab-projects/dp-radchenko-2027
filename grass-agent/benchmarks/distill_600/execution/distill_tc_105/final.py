from grass.tools import Tools

tools = Tools()

tools.v_buffer(
    input="hospitals",
    type="point",
    distance=180,
    output="distill_hospitals_ring_180m",
)
