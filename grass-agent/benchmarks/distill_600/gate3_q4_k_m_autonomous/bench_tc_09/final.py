from grass.tools import Tools
tools = Tools()

# r.mapcalc takes exactly one "expression" parameter; reference the input raster
# by name inside the expression string.
tools.r_mapcalc(expression="bench_elevation_double = elevation * 2")
