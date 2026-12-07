from grass.tools import Tools
tools = Tools()

# Convert the lakes raster to polygons
tools.v_rast_to_vect(input="lakes", output="lakes_polygons", type="area")

# Create a 100-meter buffer around the polygons
tools.v_buffer(input="lakes_polygons", output="bench_lake_buffer", distance="100")

# Rasterize the buffer
tools.v_to_rast(input="bench_lake_buffer", output="bench_lake_buffer_raster", use="cat", type="area")
