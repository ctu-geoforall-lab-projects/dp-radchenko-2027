from grass.tools import Tools
tools = Tools()

tools.v_rast_stats(
    map="geology",
    raster="elevation",
    column_prefix="elev",
    method="average"
)
