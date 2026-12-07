from grass.tools import Tools
import grass.script

tools = Tools()

# Inspect the hospitals vector map metadata to confirm its structure
hospital_info = tools.describe_vector("hospitals")

# Convert hospital points to a raster using v.to.rast
# This creates a binary raster where cells containing hospital points have value 1
hospitals_raster = tools.v_to_rast(
    "hospitals",
    "bench_hospitals_raster"
)

# Calculate Euclidean distance from each cell to nearest hospital point using r.distance
# r.distance computes the distance between a raster (from) and a vector (to)
# It fills the raster with NULL if no feature is found, otherwise sets it to NULL
# We use v.to.rast output as 'from' raster and hospitals vector as 'to' input.
bench_distance = tools.r_distance(
    from_=hospitals_raster,
    to="hospitals",
    upload="dist"
)
