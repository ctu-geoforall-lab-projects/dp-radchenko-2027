from grass.tools import Tools
tools = Tools()
import grass.script

# Step 1: Create a raster with elevation values at most 200 meters
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_mapcalc(expression="elevation_below_200 = if(elevation <= 200, elevation, null())")

# Step 2: Use r.null to ensure null values are set correctly
tools.r_null(map="elevation_below_200", setnull="null", null="null")
