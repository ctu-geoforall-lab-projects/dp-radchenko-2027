from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="basins")
    tools.r_to_vect(
        input="basins",
        output="distill_basins_vector_polys",
        type="area",
        column="value",
        flags="sv",
    )
