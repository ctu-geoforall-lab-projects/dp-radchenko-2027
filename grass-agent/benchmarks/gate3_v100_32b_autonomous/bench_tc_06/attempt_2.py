from grass.tools import Tools
tools = Tools()

# Buffer the stream network by 100 meters
tools.v_buffer(input="streams", output="bench_streams_buffer_100m", distance="100", overwrite=True)

# Rasterize the buffered areas
import grass.script
with grass.script.RegionManager():
    tools.g_region(vector="bench_streams_buffer_100m", res="10")
    tools.v_to_rast(input="bench_streams_buffer_100m", output="bench_streams_buffer_raster", use="value", value=1, overwrite=True)
