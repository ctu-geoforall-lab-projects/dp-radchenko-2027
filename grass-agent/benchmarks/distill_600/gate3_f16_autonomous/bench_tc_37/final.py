from grass.tools import Tools

tools = Tools()

# Profile curvature (first derivative in the vertical direction) of the
# elevation surface. r.slope.aspect flags:
#   -p : compute profile (vertical) curvature (default)
#   -a : compute plan (horizontal) curvature
tools.r_slope_aspect(
    elevation="elevation",
    pcurvature="bench_profile_curvature",
    format="degrees",
    precision="FCELL",
    overwrite=True,
)
