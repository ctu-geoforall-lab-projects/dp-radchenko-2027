from grass.tools import Tools
tools = Tools()

# Step 1: Compute slope and aspect from the elevation raster
tools.r_slope_aspect(
    elevation="elevation",
    aspect="aspect"
)

# Step 2: Use r.mapcalc to create a binary map for north-facing cells
tools.r_mapcalc(expression="bench_north_facing = if(aspect >= 315 || aspect <= 45, 1, 0)")
