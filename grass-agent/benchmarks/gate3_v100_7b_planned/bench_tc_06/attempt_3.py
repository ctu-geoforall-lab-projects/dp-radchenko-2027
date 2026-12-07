from grass.tools import Tools
tools = Tools()

# Buffer the stream network by 100 meters
buffer_output = "bench_streams_buffer_100m"
tools.r_buffer(input="streams", output=buffer_output, distances=100, units="meters")

# Rasterize the buffered areas
raster_output = "bench_streams_buffer_raster"
tools.v_to_rast(input=buffer_output, output=raster_output, use="attr", attribute_column="cat")
