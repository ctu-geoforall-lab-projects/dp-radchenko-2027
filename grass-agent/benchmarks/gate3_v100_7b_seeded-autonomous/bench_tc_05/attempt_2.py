from grass.tools import Tools
tools = Tools()

# Compute slope
tools.r_slope_aspect(elevation="elevation", slope="bench_slope", format="degrees")

# Generate 10-meter contour lines
tools.r_contour(elevation="elevation", output="bench_contours", step=10)
