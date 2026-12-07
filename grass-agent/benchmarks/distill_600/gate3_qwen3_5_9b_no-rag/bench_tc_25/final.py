from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.g_region(vector="geology")
    bench_geology_copy = tools.v_buffer(input="geology", output="bench_geology_copy", distance="10")
