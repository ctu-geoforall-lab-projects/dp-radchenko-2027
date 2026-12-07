from grass.tools import Tools

tools = Tools()

# Multiply the elevation raster by 2 using raster map calculation.
# r.mapcalc takes a single "expression" parameter, so the multiplication
# is written as "elevation * 2".
tools.r_mapcalc(expression="bench_elevation_double = elevation * 2")
