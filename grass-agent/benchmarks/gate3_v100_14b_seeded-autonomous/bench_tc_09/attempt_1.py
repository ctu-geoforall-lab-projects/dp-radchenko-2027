from grass.tools import Tools
tools = Tools()

# Perform the raster map calculation
tools.r_mapcalc(expression="bench_elevation_double = elevation * 2")
