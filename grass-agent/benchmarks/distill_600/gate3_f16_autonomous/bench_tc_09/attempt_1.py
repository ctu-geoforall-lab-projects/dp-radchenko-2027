from grass.tools import Tools

tools = Tools()

# r.mapcalc takes exactly one "expression" parameter; raster names are referenced
# inside the expression string. The elevation raster is DCELL (floating point),
# so it can be multiplied by an integer literal directly.
tools.r_mapcalc(expression="bench_elevation_double = elevation * 2")
