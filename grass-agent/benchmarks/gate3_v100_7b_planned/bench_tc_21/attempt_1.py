from grass.tools import Tools
tools = Tools()

# Convert lakes raster cells into vector polygons
tools.r_to_vect(input="lakes", output="bench_lakes_polygons", type="area", smooth_corners=True)
