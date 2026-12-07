from grass.tools import Tools

tools = Tools()

# Profile curvature (first derivative in the direction of steepest slope)
# from the elevation surface.
tools.r_slope_aspect(
    elevation="elevation",
    pcurvature="bench_profile_curvature",
    format="degrees",
    precision="FCELL",
    overwrite=True,
)
