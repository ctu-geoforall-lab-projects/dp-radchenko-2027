from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")

tools.r_neighbors(input="elevation", output="bench_elevation_smoothed", method="average", size="5")
