from grass.tools import Tools
tools = Tools()

# Calculate slope
tools.r_slope_aspect(elevation="elevation", slope="bench_slope", aspect="bench_aspect")
