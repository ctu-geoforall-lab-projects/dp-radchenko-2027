from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.r_grow_distance(
        input="lakes",
        distance="distill_lakes_euclid_dist",
        metric="euclidean",
    )
