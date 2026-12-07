from grass.tools import Tools
tools = Tools()

# Convert the lakes raster cells into vector polygons
tools.voronoi(input="lakes", output="bench_lakes_polygons")
