from grass.tools import Tools

tools = Tools()

# Create a raster map with elevation values kept only where <= 200 m,
# everywhere else set to NULL.
tools.r_mapcalc(
    expression="bench_elevation_below_200 = if(elevation <= 200, elevation, null())"
)
