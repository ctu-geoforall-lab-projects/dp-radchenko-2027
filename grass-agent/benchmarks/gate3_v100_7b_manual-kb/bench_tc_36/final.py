from grass.tools import Tools
tools = Tools()

# Compute slope and aspect from elevation
slope = tools.r_slope_aspect(elevation="elevation", aspect="aspect")

# Create a raster with 1 for north-facing cells and 0 otherwise
tools.r_mapcalc(expression="bench_north_facing = if(aspect >= 315 || aspect <= 45, 1, 0)")
