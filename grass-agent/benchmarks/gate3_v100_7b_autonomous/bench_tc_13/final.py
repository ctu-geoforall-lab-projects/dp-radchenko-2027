from grass.tools import Tools
tools = Tools()

# Describe the elevation raster to understand its data type and range
tools.describe_raster(map_name="elevation")

# Create the binary raster based on the elevation criteria
tools.r_mapcalc(expression="bench_high_elevation = if(elevation > 150, 1, null)")
