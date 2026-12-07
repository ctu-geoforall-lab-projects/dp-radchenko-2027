from grass.tools import Tools

tools = Tools()

# Compute slope from the elevation raster (FCELL) using the r.slope.aspect
# module. The -z flag requires a single floating-point input raster; the
# -a flag produces an aspect raster as well, which is not needed here.
tools.r_slope_aspect(
    elevation="elevation",
    slope="bench_slope_contours",
    format="degrees",
    precision="FCELL",
    overwrite=True,
)

# Generate 10-meter contour lines from the slope raster. r.contour requires a
# single input raster and an output vector map (or table).
tools.r_contour(
    input="bench_slope_contours",
    output="bench_contours",
    step=10,
    overwrite=True,
)
