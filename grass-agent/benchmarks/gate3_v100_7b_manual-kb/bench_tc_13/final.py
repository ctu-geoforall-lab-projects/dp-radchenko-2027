from grass.tools import Tools
tools = Tools()

# Create a binary raster based on elevation
tools.r_mapcalc(expression="bench_high_elevation = if(elevation > 150, 1, null())")
