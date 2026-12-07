from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_to_rast(
        input="streams",
        type="line",
        use="value",
        value=1,
        output="distill_streams_grid_10m",
    )
    tools.r_grow_distance(
        input="distill_streams_grid_10m",
        distance="distill_streams_proximity_10m",
        metric="euclidean",
        flags="m",
    )
