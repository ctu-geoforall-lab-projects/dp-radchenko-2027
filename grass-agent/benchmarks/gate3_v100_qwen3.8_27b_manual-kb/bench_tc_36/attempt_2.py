from grass.tools import Tools
tools = Tools()

# Compute aspect from elevation
tools.r_slope_aspect(elevation="elevation", aspect="aspect_raster")

# Create binary mask: 1 for north-facing (315-360 or 0-45 degrees), 0 otherwise
tools.r_mapcalc(expression="bench_north_facing = if(OR(aspect_raster >= 315, aspect_raster <= 45), 1, 0)")
