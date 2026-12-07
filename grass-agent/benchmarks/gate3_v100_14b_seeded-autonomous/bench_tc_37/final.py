from grass.tools import Tools
tools = Tools()

# Calculate slope and aspect to get the necessary derivatives for curvature
slope_map = "elevation_slope"
aspect_map = "elevation_aspect"
tools.r_slope_aspect(elevation="elevation", slope=slope_map, aspect=aspect_map)

# Calculate profile curvature using the slope map
profile_curvature_map = "bench_profile_curvature"
tools.r_profile(input=slope_map, output=profile_curvature_map, coordinates="635000,216500,645000,228500")
