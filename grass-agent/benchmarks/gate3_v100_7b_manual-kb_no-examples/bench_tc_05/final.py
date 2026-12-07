from grass.tools import Tools
tools = Tools()

# Compute slope using r.slope.aspect
tools.r_slope_aspect(elevation="elevation", slope="slope", aspect="aspect", format="degrees")

# Generate contour lines using r.contour
tools.r_contour(input="elevation", output="bench_contours", step=10)
