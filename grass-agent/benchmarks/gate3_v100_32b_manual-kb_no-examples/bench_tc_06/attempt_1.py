from grass.tools import Tools
tools = Tools()
import grass.script

# Vector buffer
tools.v_buffer(input="streams", output="bench_streams_buffer_100m", distances=100, units="meters")

# Rasterize the buffered vector
with grass.script.RegionManager():
    tools.g_region(vector="bench_streams_buffer_100m")
    tools.v_to_rast(input="bench_streams_buffer_100m", type="area", output="bench_streams_buffer_raster", use="value", value=1)
