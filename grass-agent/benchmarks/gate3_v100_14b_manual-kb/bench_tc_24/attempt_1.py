from grass.tools import Tools
tools = Tools()

# Set the computational region to the extent of the lakes raster map
with grass.script.RegionManager():
    tools.g_region(raster="lakes", flags="p")

# Use lakes as a mask
tools.r_mask(raster="lakes")

# Create a binary raster named bench_lakes_mask with 1 for lake cells and 0 elsewhere
tools.r_mapcalc(expression="bench_lakes_mask = if(isnull(lakes), 0, 1)")

# Remove the mask
tools.r_mask(flags="r")
