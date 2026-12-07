from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="soils")
    tools.v_to_rast(
        input="streams",
        type="line",
        use="value",
        value=1,
        output="distill_streams_soils_rast",
    )
    tools.r_grow_distance(
        input="distill_streams_soils_rast",
        distance="distill_streams_soils_dist",
        metric="euclidean",
        flags="m",
    )
