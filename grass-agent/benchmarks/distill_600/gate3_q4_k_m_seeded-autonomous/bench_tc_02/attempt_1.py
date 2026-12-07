from grass.tools import Tools

tools = Tools()

# r.slope.aspect generates slope (degrees) and aspect (degrees CCW from East)
# from a true elevation raster. The -a flag ensures that the current region is
# not resampled to match the elevation raster's resolution.
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_slope",
    aspect="bench_aspect",
    format="degrees",
    precision="FCELL",
    flags="a",
)
