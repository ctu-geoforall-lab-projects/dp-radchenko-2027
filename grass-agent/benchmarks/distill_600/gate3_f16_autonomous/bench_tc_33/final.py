from grass.tools import Tools
tools = Tools()

import grass.script

# Convert hospital points (vector) to a raster coverage of cell centers.
# v.to.rast uses "value" cells by default; no attribute column is needed.
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_to_rast(
        input="firestations",
        type="point",
        use="value",
        value=1,
        output="bench_hospitals_raster",
    )

# Calculate minimum Euclidean distance (in map units = meters) from each
# cell center to the nearest hospital.
tools.r_grow_distance(
    input="bench_hospitals_raster",
    distance="bench_distance",
    metric="euclidean",
)
