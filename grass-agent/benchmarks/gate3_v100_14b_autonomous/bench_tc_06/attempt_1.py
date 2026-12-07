from grass.tools import Tools
tools = Tools()

# Inspect the streams vector to verify its existence and attributes
vector_info = tools.describe_vector(map_name="streams")

# Inspect the elevation raster to verify its existence and properties
raster_info = tools.describe_raster(map_name="elevation")

# Buffer the streams vector by 100 meters
tools.v_buffer(input="streams", output="bench_streams_buffer_100m", distance="100")

# Rasterize the buffered streams vector
tools.v_to_rast(input="bench_streams_buffer_100m", output="bench_streams_buffer_raster", use="cat")
