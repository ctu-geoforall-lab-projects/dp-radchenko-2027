from grass.tools import Tools
tools = Tools()

tools.v_rast_stats(
    map="geology",
    raster="elevation",
    column_prefix="bench_geology_elevation",
    method="average"
)
