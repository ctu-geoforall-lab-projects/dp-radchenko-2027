from grass.tools import Tools

import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="geology")

    tools.v_to_rast(
        input="firestations",
        type="point",
        use="cat",
        output="distill_firestations_on_geol",
    )

    tools.r_grow(
        input="distill_firestations_on_geol",
        output="distill_firestations_expanded_5c",
        radius=5,
        metric="euclidean",
    )
