from grass.tools import Tools
tools = Tools()

# Calculate profile curvature from the elevation raster
tools.r_slope_aspect(elevation="elevation", pcurvature="bench_profile_curvature", format="percent")
