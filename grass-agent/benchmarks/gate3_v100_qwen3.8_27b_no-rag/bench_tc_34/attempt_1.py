from grass.tools import Tools
tools = Tools()

tools.v_rast_stats(
    input="geology",
    raster="elevation",
    output="bench_geology_elevation",
    column_prefix="elev",
    method="mean"
)
