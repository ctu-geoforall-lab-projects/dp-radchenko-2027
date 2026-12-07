from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.g_region(map="elevation")
    tools.r_null(map="bench_elevation_below_200", setnull=201, flags="-c")
