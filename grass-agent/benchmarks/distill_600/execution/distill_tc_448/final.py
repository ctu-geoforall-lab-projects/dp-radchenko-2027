from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_topidx(input="elevation", output="distill_twi_raw_grid", overwrite=True)
    tools.r_neighbors(
        input="distill_twi_raw_grid",
        output="distill_twi_smooth_5x5",
        size=5,
        method="average",
        overwrite=True,
    )
