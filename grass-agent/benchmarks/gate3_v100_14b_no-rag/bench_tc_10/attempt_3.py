from grass.tools import Tools
tools = Tools()

# Ensure unique output names for each run to avoid conflicts
output = "bench_geology_clipped_" + str(int(time.time()))
tools.v_intersection(a="geology", b="boundary_region", output=output, operator="and")
