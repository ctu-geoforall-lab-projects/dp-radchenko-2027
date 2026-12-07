from grass.tools import Tools

tools = Tools()

# Mean elevation per geology polygon (area weighted)
tools.v_rast_stats(
    map="geology",
    raster="elevation",
    column_prefix="elev",
    method="average",
    type="area",
    output="bench_geology_elevation",
    overwrite=True,
)
