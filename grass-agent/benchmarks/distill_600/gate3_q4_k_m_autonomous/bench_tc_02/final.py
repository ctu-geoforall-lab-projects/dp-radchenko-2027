from grass.tools import Tools

tools = Tools()

# Slope (degrees) from the elevation DEM; r.slope.aspect requires a single input raster.
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_slope",
    aspect="bench_aspect",
    format="degrees",
)
