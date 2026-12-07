from grass.tools import Tools
tools = Tools()

# Calculate slope and curvature from the elevation raster
tools.r_slope_aspect(
    elevation="elevation",
    pcurvature="bench_profile_curvature",
    format="percent"
)

# Calculate profile curvature
tools.r_profile(
    input="bench_profile_curvature",
    output="bench_profile_curvature.txt",
    coordinates="641712,226095,641546,224138,641546,222048,641049,221186",
    format="csv",
    resolution=1000
)
