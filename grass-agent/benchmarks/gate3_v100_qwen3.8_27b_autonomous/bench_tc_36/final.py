from grass.tools import Tools
tools = Tools()

# Step 1: Compute aspect from elevation
tools.r_slope_aspect(elevation="elevation", aspect="aspect_degrees")

# Step 2: Create binary mask for north-facing cells (aspect between 315 and 45 degrees)
tools.r_mapcalc(expression="bench_north_facing = if(aspect_degrees >= 315 || aspect_degrees <= 45, 1, 0)")
