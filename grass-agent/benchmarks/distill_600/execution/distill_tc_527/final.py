from grass.tools import Tools
tools = Tools()

import grass.script

# Work on the native grid of the lakes raster and restore region afterwards
with grass.script.RegionManager():
    tools.g_region(raster="lakes")

    # Distance (in map units = meters) from every cell to the nearest lake cell
    tools.r_grow_distance(
        input="lakes",
        distance="lake_dist",
        metric="euclidean",
    )

    # Concentric zones at 100 m, 250 m and 500 m from the lakes
    tools.r_mapcalc(
        expression=(
            "distill_lakes_buffer_rings = "
            "if(lake_dist <= 100, 1, "
            "if(lake_dist <= 250, 2, "
            "if(lake_dist <= 500, 3, null())))"
        )
    )
