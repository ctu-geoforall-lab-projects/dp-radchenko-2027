from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_geomorphon(
        elevation="elevation",
        forms="distill_terrain_geomorph_r15",
        search=15,
        skip=2,
        overwrite=True,
    )
