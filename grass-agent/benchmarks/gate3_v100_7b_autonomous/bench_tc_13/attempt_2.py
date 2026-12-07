from grass.tools import Tools
tools = Tools()

# Create the binary raster based on the elevation criteria
tools.r_mapcalc(expression="bench_high_elevation = if(elevation > 150, 1, null)")
