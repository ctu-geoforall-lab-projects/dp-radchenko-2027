from grass.tools import Tools
tools = Tools()

# Compute slope from the elevation raster and generate 10-meter contour lines
tools.r_slope_aspect(elevation="elevation", slope="bench_slope_contours")
tools.r_contour(input="elevation", output="bench_contours", step=10.0)
