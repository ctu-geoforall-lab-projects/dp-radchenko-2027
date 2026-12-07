from grass.tools import Tools

tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.r_grow_distance(
        input="lakes",
        value="distill_lakes_expanded_5c",
        metric="euclidean",
        maximum_distance=50,
        overwrite=True,
    )
