from grass.tools import Tools

tools = Tools()

# Dissolve geology areas (polygons) that share the same GEO_NAME attribute.
# The "GEO_NAME" column is used as the dissolve key, so features with the
# same GEO_NAME value are merged into a single dissolved polygon.
tools.v_dissolve(
    input="geology",
    output="bench_geology_dissolved",
    column="GEO_NAME",
)
