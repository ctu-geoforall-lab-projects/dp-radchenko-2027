from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="basins")
    tools.r_clump(
        input="basins",
        output="distill_basins_clumped_patches",
        title="Contiguous clumps of identical category in basins",
    )
