from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(map="elevation")
    tools.r_watershed(elevation="elevation", drainage="drainage", threshold=10, overwrite=True)
    tools.r_water_outlet(input="drainage", output="bench_basin", coordinates="640000,220000", overwrite=True)
