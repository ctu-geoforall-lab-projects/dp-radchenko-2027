from grass.tools import Tools

tools = Tools()

# Slope (degrees) from the elevation raster
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_slope_contours",
    format="degrees",
)

# Contour lines every 10 meters on the original elevation surface
tools.r_contour(
    input="elevation",
    output="bench_contours",
    step=10,
)
