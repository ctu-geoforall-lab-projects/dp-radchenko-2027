from grass.tools import Tools

tools = Tools()

# Aspect is measured in degrees clockwise from North, so "north-facing"
# corresponds to an aspect value between 315 and 45 degrees.
tools.r_slope_aspect(
    elevation="elevation",
    aspect="bench_north_facing",
    format="degrees",
    precision="FCELL",
)

# r.mapcalc expression: 1 if aspect is between 315 and 45 degrees, 0 otherwise
tools.r_mapcalc(
    expression="bench_north_facing = if(bench_north_facing >= 315 || bench_north_facing <= 45, 1, 0)",
    overwrite=True,
)
