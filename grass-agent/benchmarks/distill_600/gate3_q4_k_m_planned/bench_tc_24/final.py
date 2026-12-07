from grass.tools import Tools
tools = Tools()

# Create a binary raster mask with 1 for lake cells (lakes = 1) and 0 elsewhere.
# The lakes raster is an integer map (categories 1-5), so r.mask can be used
# directly with the default behavior of converting all non-NULL values to 1.
tools.r_mask(raster="lakes", overwrite=True)
