from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_relief(
        input="elevation",
        output="distill_elev_hillshade_nw",
        altitude=45,
        azimuth=315,
    )
