from grass.tools import Tools
tools = Tools()

# Calculate slope and aspect
tools.r_slope_aspect(elevation="elevation", slope="bench_slope", aspect="bench_aspect", format="degrees", precision="FCELL")
