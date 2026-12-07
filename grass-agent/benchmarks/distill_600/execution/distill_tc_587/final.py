from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    # Use the native grid of the lakes raster
    tools.g_region(raster="lakes")

    # Distance (in meters = map units on this grid) from valid lake cells
    tools.r_grow_distance(
        input="lakes",
        distance="lakes_proximity_dist_tmp",
        metric="euclidean",
    )

    # Zone the distances with breaks at 50, 150 and 300 meters
    tools.r_mapcalc(
        expression=(
            "distill_lakes_proximity_rings = "
            "if(lakes_proximity_dist_tmp <= 50, 1, "
            "if(lakes_proximity_dist_tmp <= 150, 2, "
            "if(lakes_proximity_dist_tmp <= 300, 3, null())))"
        )
    )
