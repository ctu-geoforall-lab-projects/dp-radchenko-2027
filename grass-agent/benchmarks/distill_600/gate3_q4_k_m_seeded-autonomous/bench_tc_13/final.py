from grass.tools import Tools

tools = Tools()

# Create a binary raster (CELL map) with value 1 where elevation > 150 m,
# and NULL elsewhere. r.mapcalc is used for floating-point comparison on an
# FCELL input raster.
tools.r_mapcalc(
    expression="bench_high_elevation = if(elevation > 150, 1, null())"
)
