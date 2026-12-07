from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_patch(
        input=["lakes", "landuse"],
        output="distill_lakes_over_landuse",
        overwrite=True,
    )
