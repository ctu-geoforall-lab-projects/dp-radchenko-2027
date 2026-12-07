from grass.tools import Tools

tools = Tools()

# Create a binary raster (CELL) with value 1 where elevation > 150 m,
# and NULL everywhere else.
tools.r_mapcalc(
    expression="bench_high_elevation = if(elevation > 150, 1, null())"
)
