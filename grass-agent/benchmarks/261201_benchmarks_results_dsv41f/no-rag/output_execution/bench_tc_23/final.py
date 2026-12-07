from grass.tools import Tools
tools = Tools()

tools.r_watershed(elevation="elevation", drainage="bench_flow_direction")
