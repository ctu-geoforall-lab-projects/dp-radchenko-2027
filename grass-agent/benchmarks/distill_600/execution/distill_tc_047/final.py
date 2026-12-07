from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.r_to_vect(
        input="lakes",
        output="distill_lakes_vector_areas",
        type="area",
    )
