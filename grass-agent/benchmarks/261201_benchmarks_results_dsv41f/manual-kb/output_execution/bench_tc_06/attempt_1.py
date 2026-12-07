from grass.tools import Tools
tools = Tools()

tools.v_buffer(input="streams", output="bench_streams_buffer_100m", distance=100, units="meters")

import grass.script
with grass.script.RegionManager():
    tools.g_region(vector="bench_streams_buffer_100m", res=100)
    tools.v_to_rast(input="bench_streams_buffer_100m", output="bench_streams_buffer_raster", use="value", value=1, type="area")
