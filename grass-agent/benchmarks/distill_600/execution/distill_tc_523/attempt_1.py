from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_slope_aspect(
        elevation="elevation",
        slope="distill_slope_for_cost",
        format="degrees",
        precision="FCELL",
        overwrite=True,
    )
    tools.r_cost(
        input="distill_slope_for_cost",
        output="distill_firestations_slope_cost",
        start_points="firestations",
        overwrite=True,
    )
