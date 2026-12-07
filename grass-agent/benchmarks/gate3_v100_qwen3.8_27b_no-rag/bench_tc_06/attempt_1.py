from grass.tools import Tools
tools = Tools()

tools.v_buffer(input="streams", output="bench_streams_buffer_100m", distance=100)

tools.v_to_rast(input="bench_streams_buffer_100m", output="bench_streams_buffer_raster", use="category")
