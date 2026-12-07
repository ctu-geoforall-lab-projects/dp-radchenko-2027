from grass.tools import Tools
tools = Tools()

# Calculate profile curvature from the elevation raster
tools.r_slope_aspect(input="elevation", elevation="profile_curvature", format="percent", method="1")
