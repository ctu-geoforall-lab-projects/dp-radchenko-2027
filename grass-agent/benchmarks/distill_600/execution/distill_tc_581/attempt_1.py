from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_viewshed(
        input="elevation",
        output="distill_viewshed_637k_224k_20m",
        coordinates="637000,224000",
        observer_elevation=20,
    )
