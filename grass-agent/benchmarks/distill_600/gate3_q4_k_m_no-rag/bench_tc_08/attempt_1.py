from grass.tools import Tools

tools = Tools()

# Binary viewshed: 1 where visible, 0 (NULL) where not visible.
# -b flag: boolean output (1/0), overwrite any existing output map.
tools.r_viewshed(
    input="elevation",
    output="bench_viewshed",
    coordinates="635000,216500",
    flags="b",
)
