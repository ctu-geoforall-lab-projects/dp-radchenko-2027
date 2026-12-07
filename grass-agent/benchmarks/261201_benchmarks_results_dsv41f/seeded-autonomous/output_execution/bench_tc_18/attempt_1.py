from grass.tools import Tools

tools = Tools()

# Merge adjacent geology polygons sharing the same GEO_NAME attribute
tools.v_dissolve(
    input="geology",
    layer="1",
    column="GEO_NAME",
    output="bench_geology_dissolved",
)
