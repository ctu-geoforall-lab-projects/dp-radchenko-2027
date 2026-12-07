from grass.tools import Tools
tools = Tools()

# Compute slope from the elevation raster
tools.r_slope_aspect(elevation="elevation", slope="slope", aspect="aspect", format="degrees")

# Generate 10-meter contour lines
tools.r_contour(input="elevation", output="bench_contours", step=10)

# Write the slope to bench_slope_contours
tools.r_mapcalc(expression="bench_slope_contours = slope")
