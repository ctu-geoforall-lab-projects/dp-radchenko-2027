from grass.tools import Tools
tools = Tools()

import grass.script

# Create the binary raster on the native grid of the elevation raster
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_mapcalc(
        expression="distill_elev_midband_mask = if(elevation >= 90 && elevation <= 120, 1, 0)"
    )
