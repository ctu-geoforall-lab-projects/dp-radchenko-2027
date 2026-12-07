from grass.tools import Tools

tools = Tools()

# The elevation raster is available as a DCELL floating-point surface.
# r.relief requires an input DEM (FCELL/DCELL) and outputs a shaded relief
# raster (CELL integer), so it's suitable for our use case.
tools.r_relief(
    input="elevation",
    output="bench_relief",
    azimuth=315,
    altitude=45,
)
