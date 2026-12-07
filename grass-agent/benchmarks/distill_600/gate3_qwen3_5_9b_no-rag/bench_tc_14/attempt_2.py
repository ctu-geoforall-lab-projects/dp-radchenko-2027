from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.v_snap(threshold=1, input="roadsmajor", output="bench_roads_clean")
    tools.v_dedup(input="bench_roads_clean", output="bench_roads_clean")
