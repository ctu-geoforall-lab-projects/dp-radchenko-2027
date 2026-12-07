from grass.tools import Tools
tools = Tools()

# Multiply elevation raster by 2 and write the result to bench_elevation_double
tools.r_mapcalc(expression="bench_elevation_double = elevation * 2")
