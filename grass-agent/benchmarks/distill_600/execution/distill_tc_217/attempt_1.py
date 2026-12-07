from grass.tools import Tools

tools = Tools()

import grass.script

# The "lakes" raster (CELL, non-NULL cells = water pixels) is the closest
# available dataset layer for "water". The dataset is a projected (UTM)
# location with 10 m x 10 m cells, so raster map units are already meters
# and metric="euclidean" distances are Euclidean meters.
# The computational region is aligned to the lakes raster inside a
# temporary region context so the user's original region is restored.
with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.r_grow_distance(
        input="lakes",
        distance="distill_lakes_proximity_m",
        metric="euclidean",
    )
