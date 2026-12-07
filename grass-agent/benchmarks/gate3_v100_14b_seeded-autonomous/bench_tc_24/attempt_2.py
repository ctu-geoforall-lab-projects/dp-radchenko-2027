from grass.tools import Tools
tools = Tools()

# Set computational region to the extent of the lakes raster
with grass.script.RegionManager():
    tools.g_region(raster="lakes", flags="p")

# Create a binary raster mask with 1 for lake cells and 0 elsewhere
tools.r_mapcalc(expression="bench_lakes_mask = if(isnull(lakes), 0, 1)")
