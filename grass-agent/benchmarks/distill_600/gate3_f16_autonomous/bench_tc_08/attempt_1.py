from grass.tools import Tools

tools = Tools()

# The elevation raster is CELL (integer), so r.viewshed can be used directly.
# r.viewshed input elevations are interpreted as meters above sea level,
# which matches the elevation raster's units (r.info -r shows min=0, max=284).
tools.r_viewshed(
    input="elevation",
    output="bench_viewshed",
    coordinates="635000,216500",
    flags="b",
)
