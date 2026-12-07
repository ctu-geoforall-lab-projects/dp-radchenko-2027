from grass.tools import Tools
import grass.script
with grass.script.RegionManager():
    tools = Tools()
    tools.g_region(raster="elevation")
    tools.r_smooth_edgepreserve(input="elevation", output="bench_elevation_smoothed", function="tukey", steps=5, memory=30, quiet=True)
