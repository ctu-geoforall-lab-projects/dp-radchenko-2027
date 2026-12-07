from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="streams", res=1)
    tools.v_buffer(input="streams", output="bench_streams_buffer", distance=200)
