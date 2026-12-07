from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_topidx(input="elevation", output="distill_elev_twi_surface")
    tools.r_neighbors(
        input="distill_elev_twi_surface",
        output="distill_elev_twi_smooth_3x3",
        size=3,
        method="average",
    )
