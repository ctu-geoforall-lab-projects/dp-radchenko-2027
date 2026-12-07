from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.r_fill_dir(input="elevation", output="bench_depressionless_elevation", direction="bench_flow_direction")
