from grass.tools import Tools
tools = Tools()

# Convert the lakes raster to polygons
tools.v_to_rast(input="lakes", output="lakes_poly", type="area", use="cat", flags="v")

# Create a 100-meter buffer around the lakes
tools.v_buffer(input="lakes_poly", output="bench_lake_buffer", distances="100", units="meters")

# Rasterize the buffered polygons
tools.v_to_rast(input="bench_lake_buffer", output="bench_lake_buffer_raster", type="area", use="cat", flags="v")
