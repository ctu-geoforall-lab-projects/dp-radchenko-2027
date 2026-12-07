from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="soils")
    tools.r_clump(
        input="soils",
        output="distill_soils_diag_clumps",
        flags="d",
    )
