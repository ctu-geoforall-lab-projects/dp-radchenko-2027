from grass.tools import Tools
tools = Tools()

# Create binary mask: 1 where lakes raster has a value, 0 elsewhere (NULL)
tools.r_mapcalc(expression="bench_lakes_mask = if(lakes, 1, 0)")
