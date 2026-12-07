from grass.tools import Tools
tools = Tools()

tools.v_buffer(input="streams", output="bench_streams_buffer_100m", distance=100, overwrite=True)
tools.v_to_rast(input="bench_streams_buffer_100m", output="bench_streams_buffer_raster", use="value", value=1, type="area", overwrite=True)
