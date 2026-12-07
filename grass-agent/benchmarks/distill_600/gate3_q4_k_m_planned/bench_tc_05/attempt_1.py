from grass.tools import Tools

tools = Tools()

# Compute slope from the elevation raster (degrees; default format)
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_slope_contours",
    flags="a",
)

# Generate 10-meter contour lines from the slope raster
tools.r_contour(
    input="bench_slope_contours",
    output="bench_contours",
    step=10,
)
