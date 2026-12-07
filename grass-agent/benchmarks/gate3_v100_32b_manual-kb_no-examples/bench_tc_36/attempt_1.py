from grass.tools import Tools
tools = Tools()

# Step 1: Compute aspect from elevation
aspect_map = "aspect_map"
tools.r_slope_aspect(elevation="elevation", aspect=aspect_map, format="degrees", precision="FCELL")

# Step 2: Create a raster named bench_north_facing with 1 for north-facing cells (aspect between 315 and 45 degrees) and 0 otherwise
tools.r_mapcalc(expression="bench_north_facing = if(aspect_map >= 315 && aspect_map <= 360 || aspect_map >= 0 && aspect_map <= 45, 1, 0)")
