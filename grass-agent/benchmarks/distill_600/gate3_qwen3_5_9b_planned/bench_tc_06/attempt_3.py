from grass.tools import Tools
import grass.script
tools = Tools()
input_stream = "streams"
output_vector = "bench_streams_buffer_100m"
raster_output = "bench_streams_buffer_raster"
distance = 100.0
with grass.script.RegionManager():
    tools.v_buffer(input=input_stream, output=output_vector, distance=distance)
    tools.v_to_rast(input=output_vector, layer="1", type="area", use="value", output=raster_output)
