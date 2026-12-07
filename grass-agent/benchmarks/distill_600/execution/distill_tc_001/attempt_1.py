from grass.tools import Tools
tools = Tools()

tools.v_buffer(
    input="hospitals",
    type="point",
    distance=250,
    output="distill_hospitals_buffer_250m",
)
