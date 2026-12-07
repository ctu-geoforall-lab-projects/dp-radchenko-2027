from grass.tools import Tools
tools = Tools()

# Compute slope from the elevation raster
tools.r_slope_aspect(elevation="elevation", slope="bench_slope_contours", aspect="bench_aspect")

# Generate 10-meter contour lines from the elevation raster
tools.r_contour(input="elevation", output="bench_contours", step=10)
