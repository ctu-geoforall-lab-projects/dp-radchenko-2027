from grass.tools import Tools
tools = Tools()

# Calculate slope and aspect from the elevation raster
tools.r_slope_aspect(elevation="elevation", aspect="bench_aspect", slope="bench_slope")
