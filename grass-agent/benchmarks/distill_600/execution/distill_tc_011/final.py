from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")

    # Topographic wetness index (ln(a / tan(beta)))
    tools.r_topidx(
        input="elevation",
        output="distill_topographic_wetness",
        overwrite=True,
    )

    # Flow accumulation grid
    tools.r_watershed(
        elevation="elevation",
        accumulation="distill_flow_accum_grid",
        overwrite=True,
    )
