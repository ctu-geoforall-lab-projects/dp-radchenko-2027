from grass.tools import Tools

tools = Tools()

# Slope (degrees) and aspect (degrees clockwise from North) derived from the
# elevation raster. r.slope.aspect is available in GRASS 8.5+.
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_slope",
    aspect="bench_aspect",
    format="degrees",
)
