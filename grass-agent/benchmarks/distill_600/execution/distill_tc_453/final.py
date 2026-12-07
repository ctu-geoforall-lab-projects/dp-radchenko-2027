from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_viewshed(
        input="elevation",
        output="distill_viewshed_641k_223k",
        coordinates="641000,223000",
        observer_elevation=2.0,
        overwrite=True,
    )
