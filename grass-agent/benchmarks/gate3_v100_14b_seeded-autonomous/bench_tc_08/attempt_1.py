from grass.tools import Tools
tools = Tools()

# Calculate binary viewshed visibility
tools.r_viewshed(
    input="elevation",
    output="bench_viewshed",
    coordinates="635000,216500",
    flags="-b"
)
