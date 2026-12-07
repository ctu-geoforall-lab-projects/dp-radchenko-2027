from grass.tools import Tools
tools = Tools()

tools.v_intersection(a="geology", b="boundary_region", output="bench_geology_clipped", operator="and")
