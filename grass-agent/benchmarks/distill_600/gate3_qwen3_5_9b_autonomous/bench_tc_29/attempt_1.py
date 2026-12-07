from grass.tools import Tools
tools = Tools()

# Create 500-meter buffers around the schools vector layer
tools.v_buffer(
    input="schools",
    output="bench_school_buffers",
    distance=500,
    type="vector"
)
