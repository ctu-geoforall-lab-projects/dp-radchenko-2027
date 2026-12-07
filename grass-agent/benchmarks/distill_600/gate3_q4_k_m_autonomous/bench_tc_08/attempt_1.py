from grass.tools import Tools

tools = Tools()

# The elevation raster is CELL (integer), so r.viewshed can be used directly.
# r.viewshed input requires a coordinate pair (x,y) as a string literal.
tools.r_viewshed(
    input="elevation",
    output="bench_viewshed",
    coordinates="635000,216500",
    flags="b",
)
