from grass.tools import Tools

tools = Tools()

# Binary viewshed (boolean output) from the elevation raster starting at
# coordinate 635000,216500. r.viewshed flags:
#   -b : boolean format: 0 = not visible / no-data, 1 = visible
tools.r_viewshed(
    input="elevation",
    output="bench_viewshed",
    coordinates="635000,216500",
    flags="b",
)
