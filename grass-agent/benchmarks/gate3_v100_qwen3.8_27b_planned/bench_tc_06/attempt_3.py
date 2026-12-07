from grass.tools import Tools
tools = Tools()

# Buffer the stream network by 100 meters
tools.v_buffer(input="streams", output="bench_streams_buffer_100m", distance=100, units="meters")

# Rasterize the buffered areas (polygons) to a raster map
tools.v_to_rast(input="bench_streams_buffer_100m", output="bench_streams_buffer_raster", type="area", use="cat")
