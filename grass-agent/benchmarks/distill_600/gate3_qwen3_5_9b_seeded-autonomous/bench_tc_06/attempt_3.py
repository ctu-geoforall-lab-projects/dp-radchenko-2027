from grass.tools import Tools
tools = Tools()
stream_vector = "streams"
output_buffer_vector = "bench_streams_buffer_100m"
output_buffer_raster = "bench_streams_buffer_raster"
distance_meters = 100.0

try:
    tools.v_buffer(input=stream_vector, output=output_buffer_vector, distance=distance_meters)
except Exception as e:
    pass

tools.v_to_rast(input=output_buffer_vector, output=output_buffer_raster, type="area", use="cat")
