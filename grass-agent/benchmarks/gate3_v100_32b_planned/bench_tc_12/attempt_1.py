from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")

tools.r_relief(input="elevation", output="bench_relief", azimuth=315, altitude=45)
