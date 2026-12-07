from grass.tools import Tools

tools = Tools()

# Dissolve geology polygons sharing the same GEO_NAME attribute.
# geology@PERMANENT is a vector map with area (polygon) features and an
# attribute table containing the GEO_NAME column.
tools.v_dissolve(
    input="geology",
    layer="1",
    column="GEO_NAME",
    output="bench_geology_dissolved",
)
