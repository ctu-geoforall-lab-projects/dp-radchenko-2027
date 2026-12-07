from grass.tools import Tools

tools = Tools()

# Compute aspect from the elevation raster (degrees, counter-clockwise from North)
tools.r_slope_aspect(
    elevation="elevation",
    aspect="bench_north_facing_tmp",
    format="degrees",
    precision="FCELL",
)

# Create a binary raster: 1 where aspect is between 315 and 45 degrees,
# otherwise 0. r.mapcalc interprets floating-point ranges correctly.
tools.r_mapcalc(
    expression=(
        "bench_north_facing = "
        "if(bench_north_facing_tmp >= 315 && bench_north_facing_tmp <= 45, 1, 0)"
    )
)
