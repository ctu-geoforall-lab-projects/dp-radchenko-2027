from grass.tools import Tools
tools = Tools()

# Step 1: Compute aspect from elevation
aspect_map = "aspect_from_elevation"
tools.r_slope_aspect(elevation="elevation", aspect=aspect_map)

# Step 2: Create bench_north_facing raster (1 for north-facing cells, 0 otherwise)
# North-facing: aspect between 315 and 360 degrees OR between 0 and 45 degrees
tools.r_mapcalc(expression="bench_north_facing = (aspect_from_elevation >= 315 || aspect_from_elevation <= 45)")
