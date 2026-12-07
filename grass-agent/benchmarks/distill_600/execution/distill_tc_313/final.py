from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_voronoi(
        input="hospitals",
        output="distill_hospitals_voronoi_areas",
        smoothness=0.25,
        thin=-1,
        overwrite=True,
    )
