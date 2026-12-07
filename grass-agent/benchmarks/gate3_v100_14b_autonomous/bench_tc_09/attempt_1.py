from grass.tools import Tools
tools = Tools()

# Inspect the elevation raster
elevation_info = tools.describe_raster(map_name="elevation")
print(elevation_info)

# Use r.mapcalc to multiply the elevation raster by 2
tools.r_mapcalc(expression="bench_elevation_double = elevation * 2")
