from grass.tools import Tools
tools = Tools()
import grass.script

# Set region using elevation raster to ensure proper extent and resolution
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

# Calculate profile curvature from the elevation raster
tools.r_slope_aspect(elevation="elevation", slope="slope", aspect="aspect")
