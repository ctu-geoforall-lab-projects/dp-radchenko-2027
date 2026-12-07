from grass.tools import Tools
tools = Tools()

# Create binary raster where elevation > 150m is marked as 1, otherwise null
tools.r_mapcalc(expression="bench_high_elevation = if(elevation > 150, 1, null)")
