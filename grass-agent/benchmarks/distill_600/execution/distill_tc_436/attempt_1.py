import grass.script
from grass.tools import Tools

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_geomorphon(
        elevation="elevation",
        forms="distill_elev_geomorphons_10_3",
        search=10,
        skip=3,
    )
