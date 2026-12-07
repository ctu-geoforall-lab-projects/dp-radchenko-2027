from grass.tools import Tools
tools = Tools()

# Calculate slope and aspect from the elevation raster
tools.r_slope_aspect(elevation="elevation", slope="elevation_slope", aspect="elevation_aspect")

# Calculate profile curvature using the slope and aspect
tools.r_profile(input="elevation_slope", output="bench_profile_curvature", format="plain", coordinates="635000,216500,645000,216500")
