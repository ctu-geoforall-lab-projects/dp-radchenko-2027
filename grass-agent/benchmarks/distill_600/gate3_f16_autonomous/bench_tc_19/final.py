from grass.tools import Tools

tools = Tools()

# Create a raster mask (CELL map) with value 1 where elevation <= 200 m,
# and NULL elsewhere. r.mapcalc boolean conditions yield CELL (integer)
# output by default on floating-point FCELL input.
tools.r_mapcalc(
    expression="bench_elevation_below_200 = if(elevation <= 200, 1, null())"
)
