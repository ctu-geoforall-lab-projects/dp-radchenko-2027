from grass.tools import Tools
tools = Tools()

# Create a binary raster mask for lakes
tools.r_mask(raster="lakes", maskcats="1", flags="r")
