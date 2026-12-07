from grass.tools import Tools
tools = Tools()

# Compute aspect from the elevation raster.
# r.slope.aspect fuses slope and aspect into a single floating-point output,
# with aspect degrees stored in the raster map's attribute table.
tools.r_slope_aspect(
    elevation="elevation",
    aspect="bench_north_facing_tmp",
)

# Create a binary raster: 1 where aspect is between 315 and 45 degrees
# (true north), and 0 elsewhere. r.mapcalc interprets floating-point
# values directly, so the aspect range is given in degrees.
tools.r_mapcalc(
    expression="bench_north_facing = if(bench_north_facing_tmp >= 315 || bench_north_facing_tmp <= 45, 1, 0)",
)
