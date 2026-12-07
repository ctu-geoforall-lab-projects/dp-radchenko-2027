from grass.tools import Tools
import grass.script
tools = Tools()

# Set computational region to match the lakes raster extent
with grass.script.RegionManager():
    tools.g_region(raster="lakes")

# Create a binary mask where lake cells (non-NULL) are 1 and everything else is NULL
# Using r.mask with default behavior (converts non-NULL to 1)
tools.r_mask(raster="lakes", overwrite="yes", quiet="yes")

# The created map 'MASK' contains 1 for lake cells, but we need a map named 'bench_lakes_mask'
# Reclassify MASK: convert 1 to 1 and NULL to 0, then rename if needed (g.rename can be used)
tools.r_mapcalc(expression="bench_lakes_mask = if(mask == 1, 1, 0)", overwrite="yes")

# Remove the temporary mask since it's no longer needed
tools.g_remove(type="raster", name="mask", quiet="yes")
