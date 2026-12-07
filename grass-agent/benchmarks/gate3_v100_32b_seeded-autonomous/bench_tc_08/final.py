from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_viewshed(input="elevation", output="bench_viewshed", coordinates="635000,216500", flags="b")
