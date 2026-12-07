from grass.tools import Tools

tools = Tools()

# v.rast.stats calculates per-polygon raster statistics uploaded to the
# geology attribute table. The "number,average" method is used here so that
# each polygon receives a single mean elevation value.
tools.v_rast_stats(
    map="geology",
    raster="elevation",
    column_prefix="elev",
    method="number,average",
)
