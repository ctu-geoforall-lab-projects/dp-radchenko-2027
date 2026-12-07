from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.v_extract(input="geology", layer="1", type="area", output="bench_geology_copy")
