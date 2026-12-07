from grass.tools import Tools
tools = Tools()

# Binary viewshed (visible = 1, not visible/null = 0) from elevation
# at coordinate 635000,216500 (inside the elevation extent)
tools.r_viewshed(
    input="elevation",
    output="bench_viewshed",
    coordinates="635000,216500",
    flags="b",
)
