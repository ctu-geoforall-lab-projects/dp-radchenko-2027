from grass.tools import Tools
tools = Tools()

# Buffer the stream network by 100 meters and save the vector buffer
tools.v_buffer(input="streams", output="bench_streams_buffer_100m", distance="100")

# Convert the buffered vector to a raster
tools.v_to_rast(input="bench_streams_buffer_100m", output="bench_streams_buffer_raster", type="boundary", use="value")
