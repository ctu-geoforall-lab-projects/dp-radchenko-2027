from grass.tools import Tools
tools = Tools()

# Create a binary raster mask for lakes
tools.r_mapcalc(expression="bench_lakes_mask = if(lakes@PERMANENT > 0, 1, 0)")
