from grass.tools import Tools
tools = Tools()

# Inspect the streams vector map to verify its existence and attributes
vector_info = tools.describe_vector(map_name="streams")
print(vector_info)

# Inspect the basins raster map to verify its existence and attributes
raster_info = tools.describe_raster(map_name="basins")
print(raster_info)

# Create a 200-meter buffer around the stream network
tools.v_buffer(input="streams", output="bench_streams_buffer", distance="200.0")

# Verify the buffer creation
buffer_info = tools.describe_vector(map_name="bench_streams_buffer")
print(buffer_info)
