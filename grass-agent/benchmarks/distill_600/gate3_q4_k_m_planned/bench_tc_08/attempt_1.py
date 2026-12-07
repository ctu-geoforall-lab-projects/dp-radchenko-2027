from grass.tools import Tools

tools = Tools()

# Calculate binary viewshed visibility from the elevation raster starting at
# coordinate 635000,216500. The -b flag produces a boolean output: 0 = not visible,
# 1 = visible.
tools.r_viewshed(
    input="elevation",
    output="bench_viewshed",
    coordinates="635000,216500",
    flags="b",
)
