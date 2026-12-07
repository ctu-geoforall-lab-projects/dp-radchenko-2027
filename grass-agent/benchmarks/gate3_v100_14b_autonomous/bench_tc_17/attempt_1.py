from grass.tools import Tools
tools = Tools()

# Inspect the elevation raster
elevation_info = tools.describe_raster(map_name="elevation")
print(elevation_info)

# Apply a 5x5 moving average filter to smooth the elevation raster
tools.r_filter(input="elevation", output="bench_elevation_smoothed", method="average", size=5)
