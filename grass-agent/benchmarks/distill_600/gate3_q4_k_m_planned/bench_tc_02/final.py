from grass.tools import Tools

tools = Tools()

# Calculate slope (degrees) from the elevation raster
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_slope",
    format="degrees",
)

# Calculate aspect (degrees counter-clockwise from East, flat areas = 0)
tools.r_slope_aspect(
    elevation="elevation",
    aspect="bench_aspect",
    flags="n",
)
