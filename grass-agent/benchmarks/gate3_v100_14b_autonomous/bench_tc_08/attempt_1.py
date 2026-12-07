from grass.tools import Tools
tools = Tools()

# Calculate viewshed from the elevation raster
tools.r_viewshed(
    input="elevation",
    coordinates="635000,216500",
    output="bench_viewshed",
    observer_elevation=10,
    max_distance=1000,
    memory=300,
    overwrite=True
)
