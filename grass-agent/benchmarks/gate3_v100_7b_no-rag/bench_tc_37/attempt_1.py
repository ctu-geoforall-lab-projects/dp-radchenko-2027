from grass.tools import Tools
tools = Tools()

# Calculate profile curvature from the elevation raster
tools.r_profile_curvature(input="elevation", output="bench_profile_curvature")
