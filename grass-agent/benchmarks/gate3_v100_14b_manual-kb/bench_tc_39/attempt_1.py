from grass.tools import Tools
tools = Tools()

# Convert the lakes raster to polygons
tools.r_to_vect(input="lakes", output="lakes_polygons", type="area")

# Create a 100-meter buffer around the lake polygons
tools.v_buffer(input="lakes_polygons", output="bench_lake_buffer", distances=100, units="meters")

# Rasterize the buffered polygons
tools.v_to_rast(input="bench_lake_buffer", output="bench_lake_buffer_raster", use="value")
