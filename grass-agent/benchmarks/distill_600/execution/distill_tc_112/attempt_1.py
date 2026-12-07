from grass.tools import Tools

tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="basins")
    tools.r_to_vect(
        input="basins",
        output="distill_basins_vector_polygons",
        type="area",
        column="value",
        overwrite=True,
    )
