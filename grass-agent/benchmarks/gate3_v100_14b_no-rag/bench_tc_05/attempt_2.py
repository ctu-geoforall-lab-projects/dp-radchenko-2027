from grass.tools import Tools
tools = Tools()

# Compute slope from the elevation raster
tools.r_slope_aspect(elevation="elevation", slope="slope", format="degrees", min_slope=0.1)

# Generate 10-meter contour lines from the elevation raster
tools.r_contour(input="elevation", output="bench_contours", step=10)

# Generate 10-meter contour lines from the slope raster
tools.r_contour(input="slope", output="bench_slope_contours", step=10)
