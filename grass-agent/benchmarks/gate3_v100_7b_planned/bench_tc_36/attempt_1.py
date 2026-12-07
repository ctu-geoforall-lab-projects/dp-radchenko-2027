from grass.tools import Tools
tools = Tools()

# Compute aspect from elevation
aspect_output = "aspect_raster"
tools.r_slope_aspect(elevation="elevation", aspect=aspect_output)

# Create a raster with 1 for north-facing cells (aspect between 315 and 45 degrees) and 0 otherwise
bench_north_facing = "bench_north_facing"
tools.r_mapcalc(expression=f"{bench_north_facing} = if({aspect_output} >= 315 || {aspect_output} <= 45, 1, 0)")
