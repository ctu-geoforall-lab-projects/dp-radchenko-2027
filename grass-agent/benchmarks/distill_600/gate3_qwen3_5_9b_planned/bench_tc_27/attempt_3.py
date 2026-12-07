from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_drain(input="elevation", output="bench_basin", overwrite=True)
