from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_neighbors(
        input="elevation",
        output="distill_elev_5x5_min",
        size=5,
        method="minimum",
    )
    tools.r_neighbors(
        input="elevation",
        output="distill_elev_5x5_max",
        size=5,
        method="maximum",
    )
    tools.r_mapcalc(
        expression="distill_elev_5x5_norm_float = (elevation - distill_elev_5x5_min) / float(distill_elev_5x5_max - distill_elev_5x5_min + 0.0001)"
    )
