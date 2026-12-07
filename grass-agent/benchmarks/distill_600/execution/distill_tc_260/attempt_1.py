from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.r_grow_distance(
        input="lakes",
        value="distill_lakes_expanded_3c",
        distance="lakes_dist_3c",
        metric="euclidean",
        maximum_distance=30,
        overwrite=True,
    )
