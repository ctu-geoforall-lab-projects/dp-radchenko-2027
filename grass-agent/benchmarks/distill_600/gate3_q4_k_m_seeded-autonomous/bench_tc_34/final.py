from grass.tools import Tools

tools = Tools()

# r.rast.stats calculates per-polygon raster statistics uploaded to the
# geology attribute table. The "number" method is used here (default) so
# that each polygon receives a single mean elevation value.
tools.r_rast_stats(
    map="geology",
    raster="elevation",
    column_prefix="elev",
    method="number,average",
)
