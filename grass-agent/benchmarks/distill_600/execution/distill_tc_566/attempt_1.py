from grass.tools import Tools
import grass.script

tools = Tools()

# Ensure we work on the native grid of the elevation raster without
# permanently altering the user's computational region.
with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    # Compute the viewshed from the observer location (638000, 223000)
    # with an observer height of 15 m above the ground.
    tools.r_viewshed(
        input="elevation",
        output="distill_viewshed_638k_223k_15m",
        coordinates="638000,223000",
        observer_elevation=15,
    )
