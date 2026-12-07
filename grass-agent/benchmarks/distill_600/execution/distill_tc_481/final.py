from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_cost(
        input="elevation",
        start_points="hospitals",
        output="distill_hospitals_elev_cost",
    )
