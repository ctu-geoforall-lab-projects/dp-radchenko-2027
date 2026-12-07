from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="soils")
    tools.v_to_rast(
        input="streams",
        type="line",
        output="distill_streams_on_soils_grid",
        use="value",
        value=1,
    )
    tools.r_grow_distance(
        input="distill_streams_on_soils_grid",
        distance="distill_streams_dist_grid",
        metric="euclidean",
    )
