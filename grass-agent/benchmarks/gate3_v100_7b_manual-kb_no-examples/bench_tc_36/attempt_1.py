from grass.tools import Tools
tools = Tools()

# Compute aspect from elevation
aspect_raster = tools.r_slope_aspect(elevation="elevation", aspect="aspect_raster", format="degrees")

# Create a binary raster based on the aspect
tools.r_mapcalc(expression="bench_north_facing = if(aspect_raster >= 315 || aspect_raster <= 45, 1, 0)", aspect_raster=aspect_raster)
