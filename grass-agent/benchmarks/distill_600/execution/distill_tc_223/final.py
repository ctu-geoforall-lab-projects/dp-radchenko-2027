from grass.tools import Tools
tools = Tools()

import grass.script

binary_roads = "distill_roadsmajor_binary_rast"
distance_m = "distill_roadsmajor_dist_m"

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_to_rast(
        input="roadsmajor",
        type="line",
        use="value",
        value=1,
        output=binary_roads,
        overwrite=True,
    )
    tools.r_grow_distance(
        input=binary_roads,
        distance=distance_m,
        metric="euclidean",
        flags="m",
        overwrite=True,
    )
