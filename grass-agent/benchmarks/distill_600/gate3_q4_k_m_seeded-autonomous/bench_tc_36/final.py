from grass.tools import Tools

tools = Tools()

# Compute aspect from elevation (degrees counter-clockwise from East)
tools.r_slope_aspect(
    elevation="elevation",
    aspect="bench_north_facing_tmp",
    format="degrees",
)

# Create a raster with 1 for north-facing cells (315-45 degrees) and 0 elsewhere
tools.r_mapcalc(
    expression=(
        "bench_north_facing = "
        "if(bench_north_facing_tmp >= 315 || bench_north_facing_tmp <= 45, 1, 0)"
    )
)
