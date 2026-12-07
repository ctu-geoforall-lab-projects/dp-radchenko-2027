from grass.tools import Tools
tools = Tools()

# geology@PERMANENT has an attribute column GEO_NAME (CHARACTER) - dissolve
# adjacent polygons that share the same GEO_NAME value.
tools.v_dissolve(
    input="geology",
    layer="1",
    column="GEO_NAME",
    output="bench_geology_dissolved",
    overwrite=True,
)
