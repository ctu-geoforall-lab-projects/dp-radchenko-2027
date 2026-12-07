from grass.tools import Tools
tools = Tools()

# Step 1: Compute aspect from the elevation raster
tools.r_slope_aspect(elevation="elevation", aspect="aspect_rast")

# Step 2: Create bench_north_facing raster (1 for aspect 315–45°, 0 otherwise)
tools.r_mapcalc(
    expression="bench_north_facing = if(isnull(aspect_rast), 0, if(aspect_rast >= 315 || aspect_rast <= 45, 1, 0))"
)
