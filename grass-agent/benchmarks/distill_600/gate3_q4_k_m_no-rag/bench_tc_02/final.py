from grass.tools import Tools

tools = Tools()

# Slope (degrees) from the elevation raster
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_slope",
    format="degrees",
)

# Aspect (degrees) from the elevation raster
tools.r_slope_aspect(
    elevation="elevation",
    aspect="bench_aspect",
    format="degrees",
)
