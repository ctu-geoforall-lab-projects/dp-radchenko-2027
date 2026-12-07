from grass.tools import Tools
tools = Tools()

# Compute aspect from elevation
aspect_raster = "aspect_raster"
tools.r_slope_aspect(elevation="elevation", aspect=aspect_raster)

# Create a raster named bench_north_facing with 1 for north-facing cells (aspect between 315 and 45 degrees)
bench_north_facing = "bench_north_facing"
tools.r_mapcalc(expression=f"{bench_north_facing} = if({aspect_raster} >= 315 && {aspect_raster} <= 45, 1, 0)")
