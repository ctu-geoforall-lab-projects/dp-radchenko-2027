from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_patch(input=["lakes", "basins"], output="distill_lakes_over_basins")
    tools.r_neighbors(input="distill_lakes_over_basins", output="distill_lakes_basins_mode3x3", method="mode", size=3)
