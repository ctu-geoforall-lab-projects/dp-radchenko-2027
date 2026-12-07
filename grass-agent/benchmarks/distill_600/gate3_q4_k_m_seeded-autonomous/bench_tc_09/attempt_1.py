from grass.tools import Tools

tools = Tools()

# Multiply the elevation raster by 2 using raster map calculation.
# r.mapcalc takes exactly one "expression" parameter; no other raster
# names can be passed as separate keyword arguments.
tools.r_mapcalc(expression="bench_elevation_double = elevation * 2")
