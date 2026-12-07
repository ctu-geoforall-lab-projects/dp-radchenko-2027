from grass.tools import Tools
tools = Tools()
import grass.script

# Create a binary raster named bench_high_elevation containing 1 where elevation is greater than 150 meters and null elsewhere.
tools.r_mapcalc(expression="bench_high_elevation = if(elevation > 150, 1, null())")
