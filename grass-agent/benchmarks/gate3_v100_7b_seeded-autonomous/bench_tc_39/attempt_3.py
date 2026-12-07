from grass.tools import Tools
tools = Tools()

# Convert the lakes raster to polygons
polygon_map = tools.r_to_vect(input="lakes", output="bench_lake_polygons", type="area")

# Create a 100-meter buffer around the lakes
buffer_map = tools.v_buffer(input=polygon_map, output="bench_lake_buffer", distance=100, units="meters")

# Rasterize the buffered polygons
tools.v_to_rast(input=buffer_map, output="bench_lake_buffer_raster", use="cat")
