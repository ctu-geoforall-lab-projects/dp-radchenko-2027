from grass.tools import Tools

tools = Tools()

# Use r.mapcalc to create a binary raster mask (1 where lakes, NULL elsewhere)
tools.r_mapcalc(expression="bench_lakes_mask = if(lakes == 1, 1, null())")
