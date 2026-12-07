from grass.tools import Tools
tools = Tools()
output_vector = "bench_streams_buffer_100m"
raster_output = "bench_streams_buffer_raster"
input_stream = "streams"
distances = 100.0
units = "meters"
tools.v_buffer(input=input_stream, output=output_vector, distances=distances, units=units)
tools.v_to_rast(input=output_vector, layer="1", type="area", output=raster_output)
