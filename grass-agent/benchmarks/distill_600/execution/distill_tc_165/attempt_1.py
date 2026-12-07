from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_to_rast(
        input="firestations",
        type="point",
        use="cat",
        output="distill_firestations_cat_rast",
        overwrite=True,
    )
    tools.r_grow_distance(
        input="distill_firestations_cat_rast",
        distance="distill_firestations_proximity_m",
        metric="euclidean",
        flags="m",
        overwrite=True,
    )
