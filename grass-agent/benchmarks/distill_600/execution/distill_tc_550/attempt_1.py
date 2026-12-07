from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_voronoi(input="hospitals", output="distill_hospitals_voronoi")
