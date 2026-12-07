from grass.tools import Tools
tools = Tools()

# Convert the lakes raster cells into vector polygons
tools.r_to_v(input="lakes", output="bench_lakes_polygons", type="area")
