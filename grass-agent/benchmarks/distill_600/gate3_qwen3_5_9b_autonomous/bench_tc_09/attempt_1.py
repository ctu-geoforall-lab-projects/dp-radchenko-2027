from grass.tools import Tools
tools = Tools()

# Inspect the elevation raster to understand its properties before processing
elevation_info = tools.describe_raster(map_name="elevation")
print(f"Elevation raster info: {elevation_info}")

# Multiply elevation by 2 using r.mapcalc
tools.r_mapcalc(expression="bench_elevation_double = elevation * 2")
