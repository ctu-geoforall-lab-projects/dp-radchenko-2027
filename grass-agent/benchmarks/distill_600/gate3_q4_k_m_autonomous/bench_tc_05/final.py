from grass.tools import Tools

tools = Tools()

# Compute slope from the elevation raster (FCELL floating-point)
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_slope_contours",
    format="degrees",
    precision="FCELL",
)

# Generate 10-meter contour lines from the slope map
tools.r_contour(
    input="bench_slope_contours",
    output="bench_contours",
    step=10,
)
