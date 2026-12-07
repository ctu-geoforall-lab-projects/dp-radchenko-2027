from grass.tools import Tools
tools = Tools()

# Compute slope and aspect from elevation
aspect_raster = tools.r_slope_aspect(elevation="elevation", aspect="aspect_raster", format="degrees", precision="FCELL")

# Create a raster with 1 for north-facing cells (aspect between 315 and 45 degrees) and 0 otherwise
tools.r_mapcalc(expression="bench_north_facing = if(aspect_raster >= 315 || aspect_raster <= 45, 1, 0)")
