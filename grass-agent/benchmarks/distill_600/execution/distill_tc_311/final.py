from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    tools.r_geomorphon(
        elevation="elevation",
        forms="distill_elev_geomorphons_r15",
        search=15,
        skip=0,
        flat=1,
        comparison="anglev1",
        overwrite=True,
    )
