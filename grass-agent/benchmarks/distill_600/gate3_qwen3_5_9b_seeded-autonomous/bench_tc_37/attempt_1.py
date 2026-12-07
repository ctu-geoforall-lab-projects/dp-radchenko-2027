from grass.tools import Tools
tools = Tools()

# Calculate slope aspect first (slope is needed for profile curvature)
tools.r_slope_aspect(elevation="elevation", slope="bench_slope", aspect="bench_aspect")

# Calculate profile curvature from the elevation raster and output to bench_profile_curvature
tools.r_slope_aspect_elevation("elevation", pcurvature="bench_profile_curvature")
