from grass.tools import Tools
import grass.script
tools = Tools()
stream_vector = "streams"
buffer_distance = 100
tools.g_region(raster="elevation", flags="p")
tools.v_buffer(input=stream_vector, output="bench_streams_buffer_100m", distances=[buffer_distance], units="meters")
with grass.script.RegionManager():
    tools.g_region(vector="bench_streams_buffer_100m", flags="a")
    tools.v_to_rast(input="bench_streams_buffer_100m", output="bench_streams_buffer_raster", raster=True, type=0)
