from grass.tools import Tools
tools = Tools()

# Extract streams
tools.r_stream_extract(
    elevation="elevation",
    threshold=100,  # Set threshold for stream extraction
    stream_raster="stream_raster",
    stream_vector="stream_vector"
)

# Buffer the stream network by 100 meters
tools.v_buffer(
    input="stream_vector",
    output="bench_streams_buffer_100m",
    distance=100,  # Buffer distance in meters
    units="meters"  # Units of distance
)

# Rasterize the buffered areas
tools.v_to_rast(
    input="bench_streams_buffer_100m",
    output="bench_streams_buffer_raster",
    use="cat"  # Use categories from the vector map
)
