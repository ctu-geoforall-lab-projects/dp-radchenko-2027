from grass.tools import Tools
tools = Tools()

tools.r_slope_aspect(
    elevation="elevation",
    pcurvature="bench_profile_curvature",
    precision="FCELL",
)
