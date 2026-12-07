from grass.tools import Tools
tools = Tools()

# Step 1: Compute aspect from elevation using r.slope_aspect
# Default aspect is in degrees counter-clockwise from East (0=E, 90=N, 180=W, 270=S)
# We want north-facing cells: aspect between 315 and 45 degrees (or equivalently -45 to +45)
aspect_output = "aspect"
tools.r_slope_aspect(
    elevation="elevation",
    aspect=aspect_output,
    format="degrees",
    precision="FCELL"
)

# Step 2: Create a raster with 1 for north-facing cells (315-45 degrees wrap-around) and 0 otherwise
# Use r.mapcalc to create bench_north_facing based on aspect values
tools.r_mapcalc(
    expression="bench_north_facing = if(aspect >= 315, 1, if(aspect <= 45, 1, 0))"
)
