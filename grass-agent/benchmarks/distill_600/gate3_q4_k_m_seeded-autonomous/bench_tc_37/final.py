from grass.tools import Tools

tools = Tools()

# Profile curvature (second derivative) from the elevation raster.
# r.slope.aspect's tcurvature parameter produces profile (vertical)
# curvature as a floating-point FCELL raster.
tools.r_slope_aspect(
    elevation="elevation",
    tcurvature="bench_profile_curvature",
    precision="FCELL",
    overwrite=True,
)
