from grass.tools import Tools
tools = Tools()

# Buffer the hospital points by 200 m. v.buffer fuses (dissolves) overlapping
# buffer geometries by default, producing a single merged polygon coverage.
tools.v_buffer(
    input="hospitals",
    output="hospitals_buf200m",
    type="point",
    distance=200.0,
)

# Dissolve the buffered polygons into the final consolidated map.
tools.v_dissolve(
    input="hospitals_buf200m",
    output="distill_hospitals_buf200m",
)
