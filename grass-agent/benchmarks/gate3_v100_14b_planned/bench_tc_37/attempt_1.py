from grass.tools import Tools
tools = Tools()

# Calculate slope and curvature from the elevation raster
tools.r_slope_aspect(elevation="elevation", pcurvature="bench_pcurvature", tcurvature="bench_tcurvature")

# Extract profile curvature from the slope and curvature rasters
tools.r_profile(input="bench_pcurvature", output="bench_profile_curvature.csv", coordinates="635000,216500,636000,217500")
