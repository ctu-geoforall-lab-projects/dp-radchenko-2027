from grass.tools import Tools
import grass.script
tools = Tools()

with grass.script.RegionManager():
    tools.v_dissolve(input="hospitals", output="bench_hospitals_hull")
