from grass.tools import Tools
tools = Tools()

# Buffer the streams vector by 100 meters
tools.v_buffer(input="streams", output="bench_streams_buffer_100m", distance=100)

# Rasterize the buffered streams vector
tools.v_to_rast(input="bench_streams_buffer_100m", output="bench_streams_buffer_raster", use="cat")
