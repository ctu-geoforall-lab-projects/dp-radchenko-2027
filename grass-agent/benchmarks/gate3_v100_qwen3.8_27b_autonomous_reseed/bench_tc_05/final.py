from grass.tools import Tools
tools = Tools()

# Compute slope (degrees) from the elevation raster
tools.r_slope_aspect(elevation="elevation", slope="bench_slope_contours")

# Generate 10-meter contour lines from the elevation raster
tools.r_contour(input="elevation", output="bench_contours", step=10)
