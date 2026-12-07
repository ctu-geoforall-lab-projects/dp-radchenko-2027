from grass.tools import Tools
tools = Tools()

# Step 1: Buffer the stream network by 100 meters
stream_buffer = tools.v_buffer(input="streams", output="bench_streams_buffer_100m", distance=100, minordistance=100, units="meters")

# Step 2: Rasterize the buffered areas
tools.v_to_rast(input="bench_streams_buffer_100m", output="bench_streams_buffer_raster", use="value", value=1)
