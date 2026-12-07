from grass.tools import Tools
tools = Tools()

# Calculate the viewshed
tools.r_viewshed(input="elevation", output="bench_viewshed", coordinates="635000,216500", observer_elevation=100, max_distance=10000, memory=500)

# Convert the viewshed to a binary raster
tools.r_mapcalc(expression="bench_viewshed_binary = if(bench_viewshed > 0, 1, 0)")
