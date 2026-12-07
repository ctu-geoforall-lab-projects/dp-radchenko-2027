from grass.tools import Tools
tools = Tools()

# Inspect the elevation raster to verify its data type and extent
elevation_info = tools.describe_raster(map_name="elevation")

# Calculate slope and aspect from the elevation raster
tools.r_slope_aspect(elevation="elevation", aspect="bench_aspect", slope="bench_slope")
