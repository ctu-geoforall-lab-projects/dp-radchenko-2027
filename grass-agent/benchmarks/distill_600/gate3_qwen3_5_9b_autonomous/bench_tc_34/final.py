from grass.tools import Tools
tools = Tools()
tools.v_rast_stats(
    map="geology",
    layer="1",
    type="area",
    raster="elevation",
    column_prefix="elev",
    method="average",
    overwrite=True,
    flags="-c"
)
