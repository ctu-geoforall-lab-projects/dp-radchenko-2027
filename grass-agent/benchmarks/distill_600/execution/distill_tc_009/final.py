from grass.tools import Tools
tools = Tools()

# Straight-line (Euclidean) distance from every cell to the nearest
# valid (non-NULL) cell of the lakes raster.
tools.r_grow_distance(
    input="lakes",
    distance="distill_lakes_proximity",
    metric="euclidean",
)
