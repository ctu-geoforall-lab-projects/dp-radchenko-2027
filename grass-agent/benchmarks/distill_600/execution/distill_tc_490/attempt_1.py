from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.r_grow(
        input="lakes",
        output="distill_lakes_grown_5cells",
        radius=5,
    )
