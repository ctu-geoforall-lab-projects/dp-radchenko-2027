from grass.tools import Tools
tools = Tools()

# Create a raster map with buffer zones around lakes
tools.r_buffer(input="lakes", output="lakes_buffer", distances=1000, units="meters")

# Use r.mapcalc to create a binary mask where lake cells have value 1 and others 0
tools.r_mapcalc(expression="bench_lakes_mask = if(isnull(lakes_buffer), 0, 1)")
