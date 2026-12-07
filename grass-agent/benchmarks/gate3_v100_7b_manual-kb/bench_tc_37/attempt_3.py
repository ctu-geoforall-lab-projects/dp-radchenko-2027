from grass.tools import Tools
tools = Tools()

# Calculate slope and aspect from elevation raster
slope_aspect_output = "slope_aspect"
tools.r_slope_aspect(elevation="elevation", slope=slope_aspect_output, aspect=None, format="degrees", precision="FCELL")

# Calculate profile curvature from the slope and aspect raster
tools.r_profile(input=slope_aspect_output, output="bench_profile_curvature", resolution="30")
