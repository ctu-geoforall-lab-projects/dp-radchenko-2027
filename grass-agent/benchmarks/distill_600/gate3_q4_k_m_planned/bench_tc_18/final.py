from grass.tools import Tools

tools = Tools()

# Dissolve adjacent geology polygons sharing the same GEO_NAME attribute.
# v.dissolve fuses areas with identical attribute values by default,
# so GEO_NAME is passed as the column parameter.
tools.v_dissolve(
    input="geology",
    column="GEO_NAME",
    output="bench_geology_dissolved",
)
