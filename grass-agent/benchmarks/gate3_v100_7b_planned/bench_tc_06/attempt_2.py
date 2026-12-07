from grass.tools import Tools
tools = Tools()

# Buffer the stream network by 100 meters
tools.r_buffer(input="streams", output="bench_streams_buffer_100m", distances=100, units="meters")

# Rasterize the buffered areas
tools.v_to_rast(input="bench_streams_buffer_100m", layer="1", type="area", output="bench_streams_buffer_raster", use="attr")
