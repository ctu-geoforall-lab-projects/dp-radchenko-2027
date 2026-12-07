from grass.tools import Tools

tools = Tools()

# Profile curvature (second derivative in the direction of the gradient)
# from the elevation raster.
tools.r_slope_aspect(
    elevation="elevation",
    pcurvature="bench_profile_curvature",
    format="degrees",
    precision="FCELL",
)
