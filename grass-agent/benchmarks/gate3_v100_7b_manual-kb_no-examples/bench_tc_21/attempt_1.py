from grass.tools import Tools
tools = Tools()

# Convert the lakes raster cells into vector polygons
output_vector = "bench_lakes_polygons"
tools.r_to_vect(input="lakes", output=output_vector, type="area", flags="s")
