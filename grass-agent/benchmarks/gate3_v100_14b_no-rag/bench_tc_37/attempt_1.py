from grass.tools import Tools
tools = Tools()

# Calculate profile curvature from the elevation raster
tools.r_slope_aspect(input="elevation", elevation="elevation", aspect="aspect", slope="slope", pcurvature="bench_profile_curvature")
