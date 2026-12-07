from grass.tools import Tools

tools = Tools()

# Use r.mask with maskcats="*" to create a binary raster mask (1 where lakes,
# NULL everywhere else). The -r flag removes any existing mask first.
tools.r_mask(raster="lakes", maskcats="*", flags="r")
