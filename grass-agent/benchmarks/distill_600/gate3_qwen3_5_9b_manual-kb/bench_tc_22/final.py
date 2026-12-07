from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="roadsmajor")
    tools.v_extract(input="roadsmajor", layer="-1", type="line,boundary", output="bench_named_roads", new=0, overwrite=1)
