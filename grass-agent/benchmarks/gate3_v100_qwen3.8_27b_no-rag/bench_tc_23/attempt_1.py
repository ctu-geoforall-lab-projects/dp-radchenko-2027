from grass.tools import Tools
tools = Tools()

tools.r_watershed(elevation="elevation", direction="bench_flow_direction")
