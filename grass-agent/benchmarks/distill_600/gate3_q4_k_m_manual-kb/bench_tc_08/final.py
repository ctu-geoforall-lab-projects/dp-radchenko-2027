from grass.tools import Tools

tools = Tools()

# Binary viewshed (boolean) from the elevation raster, starting at the given
# viewpoint coordinate (East,North). -b flag: output is 0 (invisible) or 1 (visible).
tools.r_viewshed(
    input="elevation",
    output="bench_viewshed",
    coordinates="635000,216500",
    flags="b",
    overwrite=True,
)
