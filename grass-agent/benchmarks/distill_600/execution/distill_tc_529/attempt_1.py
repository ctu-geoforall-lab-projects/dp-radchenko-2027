from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_viewshed(
        input="elevation",
        output="distill_viewshed_636500_224500",
        coordinates="636500,224500",
        observer_elevation=2.0,
        max_distance=3000,
        overwrite=True,
    )
