from grass.tools import Tools
tools = Tools()

# Create a binary raster mask for lakes
tools.r_mapcalc(expression="bench_lakes_mask = if(isnull(lakes), 0, 1)")
