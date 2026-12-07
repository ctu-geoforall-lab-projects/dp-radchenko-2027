from grass.tools import Tools

tools = Tools()

# Create a raster map with value = elevation everywhere, except where
# elevation > 200 m, which gets set to NULL.
tools.r_mapcalc(
    expression="bench_elevation_below_200 = if(elevation <= 200, elevation, null())"
)
