from grass.tools import Tools
tools = Tools()
import grass.script

# Buffer the stream network by 100 meters
tools.v_buffer(input="streams", output="bench_streams_buffer_100m", distances=100, units="meters")

# Rasterize the buffered areas
with grass.script.RegionManager():
    tools.g_region(vector="bench_streams_buffer_100m", res=10)
    tools.v_to_rast(input="bench_streams_buffer_100m", type="area", output="bench_streams_buffer_raster", use="value", value=1)
