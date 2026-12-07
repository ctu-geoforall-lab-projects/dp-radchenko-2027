from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation", flags="-p")
    tools.r_kernel(input="elevation", output="bench_elevation_smoothed", kernel="box", size=5)
