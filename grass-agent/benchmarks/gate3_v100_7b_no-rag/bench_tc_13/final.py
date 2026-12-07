from grass.tools import Tools
tools = Tools()

# Create a binary raster named bench_high_elevation with elevation greater than 150 meters
tools.r_mapcalc(expression="bench_high_elevation = if(elevation > 150, 1, null())")
