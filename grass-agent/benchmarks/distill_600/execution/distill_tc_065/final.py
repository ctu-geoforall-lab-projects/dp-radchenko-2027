from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    tools.r_neighbors(
        input="elevation",
        output="distill_elev_min_5x5",
        size=5,
        method="minimum",
    )
    tools.r_neighbors(
        input="elevation",
        output="distill_elev_max_5x5",
        size=5,
        method="maximum",
    )

    tools.r_mapcalc(
        expression=(
            "distill_local_height_norm = "
            "if((distill_elev_max_5x5 - distill_elev_min_5x5) == 0, null(), "
            "(elevation - distill_elev_min_5x5) / "
            "(distill_elev_max_5x5 - distill_elev_min_5x5))"
        )
    )
