from grass.tools import Tools
tools = Tools()

# Set the computational region to the extent of the elevation map
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

# Create a new raster with elevation values below 200 meters
tools.r_mapcalc(expression="bench_elevation_below_200 = if(elevation <= 200, elevation, null())")

# Set null values in the new raster where elevation is above 200 meters
tools.r_null(map="bench_elevation_below_200", setnull="200+")
