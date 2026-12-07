from grass.tools import Tools

tools = Tools()

# Distance (in map units = meters, given the projected 10 m region) from each
# cell to the nearest non-null cell of the lakes raster.
tools.r_grow_distance(
    input="lakes",
    distance="lakes_dist",
)

# Reclassify the distance raster into concentric zones:
#   zone 1: within  50 m of water
#   zone 2:  50 - 150 m
#   zone 3: 150 - 300 m
tools.r_mapcalc(
    expression=(
        "distill_lakes_ring_buffers = "
        "if(lakes_dist >= 0 && lakes_dist <= 50, 1, "
        "if(lakes_dist > 50 && lakes_dist <= 150, 2, "
        "if(lakes_dist > 150 && lakes_dist <= 300, 3, null())))"
    )
)
