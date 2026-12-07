from grass.tools import Tools
import grass.script

tools = Tools()

# Ensure the native grid of the elevation raster is used, restoring the
# original computational region afterwards.
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_relief(
        input="elevation",
        output="distill_elev_hillshade_315",
        altitude=40,
        azimuth=315,
    )
