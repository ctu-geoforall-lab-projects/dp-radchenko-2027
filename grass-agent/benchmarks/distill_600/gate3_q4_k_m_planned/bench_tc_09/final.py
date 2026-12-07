from grass.tools import Tools

tools = Tools()

# Multiply elevation by 2 using raster map calculation.
# Inputs: elevation (CELL)
# Outputs: bench_elevation_double (CELL)
tools.r_mapcalc(expression="bench_elevation_double = elevation * 2")
