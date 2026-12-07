from grass.tools import Tools
tools = Tools()

# Set up the computational region to match the extent of the elevation raster
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

# Create a raster where elevation is at most 200 meters
tools.r_mapcalc(expression="bench_elevation_below_200 = if(elevation <= 200, elevation, null())")
