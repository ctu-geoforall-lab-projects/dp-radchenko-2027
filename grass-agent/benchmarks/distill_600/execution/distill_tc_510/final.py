from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_viewshed(
        input="elevation",
        output="distill_viewshed_639500_221500",
        coordinates="639500,221500",
        observer_elevation=2.5,
    )
