from grass.tools import Tools

tools = Tools()

# Compute aspect from the elevation raster
tools.r_slope_aspect(
    elevation="elevation",
    aspect="bench_north_facing_aspect",
)

# Create a binary raster: 1 where aspect is between 315 and 45 degrees, 0 otherwise
tools.r_mapcalc(
    expression="bench_north_facing = if(bench_north_facing_aspect >= 315 && bench_north_facing_aspect <= 45, 1, 0)"
)
