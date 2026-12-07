from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_neighbors(
        input="elevation",
        output="distill_elev_3x3_min",
        size=3,
        method="minimum",
    )
    tools.r_neighbors(
        input="elevation",
        output="distill_elev_3x3_max",
        size=3,
        method="maximum",
    )
    tools.r_mapcalc(
        expression=(
            "distill_elev_3x3_norm_safe = "
            "if(distill_elev_3x3_max == distill_elev_3x3_min, null(), "
            "(elevation - distill_elev_3x3_min) / (distill_elev_3x3_max - distill_elev_3x3_min))"
        )
    )
