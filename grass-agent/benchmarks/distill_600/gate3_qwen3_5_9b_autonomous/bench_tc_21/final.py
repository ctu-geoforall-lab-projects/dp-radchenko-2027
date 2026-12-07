from grass.tools import Tools
tools = Tools()

# Convert the lakes raster cells to vector polygons (area type)
tools.r_to_vect(input="lakes", output="bench_lakes_polygons", type="area")
