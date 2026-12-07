from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_to_rast(
        input="roadsmajor",
        output="distill_roadsmajor_grid_10m",
        use="value",
        value=1,
        type="line",
    )
    tools.r_grow_distance(
        input="distill_roadsmajor_grid_10m",
        distance="distill_roadsmajor_euclid_dist",
        metric="euclidean",
        flags="m",
    )
