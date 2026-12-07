from grass.tools import Tools

tools = Tools()

# Create a raster map with value 1 (TRUE) everywhere, except where
# elevation > 200 m, which is set to NULL.
tools.r_mapcalc(
    expression="bench_elevation_below_200 = if(elevation <= 200, 1, null())"
)
