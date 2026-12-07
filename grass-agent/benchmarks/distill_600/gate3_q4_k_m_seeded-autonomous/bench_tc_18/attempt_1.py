from grass.tools import Tools

tools = Tools()

# Dissolve adjacent geology polygons that share the same GEO_NAME attribute.
# The "GEO_NAME" column is a string (character) column; v.dissolve fuses areas
# with identical values in this column. Note that multiple areas sharing the
# same value but not touching are also merged into one multipart feature.
tools.v_dissolve(
    input="geology",
    output="bench_geology_dissolved",
    column="GEO_NAME",
)
