from grass.tools import Tools

tools = Tools()

# Create a binary raster (CELL) with value 1 where elevation > 150 m,
# NULL everywhere else. r.mapcalc interprets "!" as logical NOT.
tools.r_mapcalc(expression="bench_high_elevation = if(elevation > 150, 1, null())")
