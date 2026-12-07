from grass.tools import Tools
tools = Tools()

# Use r.mapcalc to multiply the elevation raster by 2
tools.r_mapcalc(expression="bench_elevation_double = elevation * 2")
