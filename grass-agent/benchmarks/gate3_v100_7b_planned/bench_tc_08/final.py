from grass.tools import Tools
tools = Tools()

# Calculate the viewshed
tools.r_viewshed(
    input="elevation",
    output="bench_viewshed",
    coordinates="635000,216500",
    observer_elevation=1.75,
    memory=500,
    flags="b"
)
