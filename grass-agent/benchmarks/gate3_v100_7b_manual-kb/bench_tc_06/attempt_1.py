from grass.tools import Tools
tools = Tools()

# Extract stream network with a threshold of 1000
tools.r_stream_extract(elevation="elevation", threshold=1000, stream_raster="streams_raster", stream_vector="streams_vector")

# Buffer the stream network by 100 meters
tools.v_buffer(input="streams_vector", output="streams_buffer_vector", distances="100", units="meters")

# Rasterize the buffered areas
tools.v_to_rast(input="streams_buffer_vector", output="bench_streams_buffer_raster", use="cat")

# Display the buffered raster
tools.d_rast(map="bench_streams_buffer_raster")
