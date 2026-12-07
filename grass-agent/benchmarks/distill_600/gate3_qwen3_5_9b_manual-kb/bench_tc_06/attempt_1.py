from grass.tools import Tools
import grass.script
tools = Tools()
stream_vector = "streams"
buffer_distance = 100
tools.g_region(map="elevation", flags="-p")
tools.v_buffer(input=stream_vector, output="bench_streams_buffer_100m", distances=[buffer_distance], units="meters")
import grass.script
with grass.script.RegionManager():
    tools.g_region(rast="bench_streams_buffer_raster", flags="-a")
    tools.v_to_rast(input="bench_streams_buffer_100m", output="bench_streams_buffer_raster", type="area", use="cat")
