from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation", proj="-p")
tools.r_smooth_edgepreserve(input="elevation", output="bench_elevation_smoothed", function="tukey", threshold=5, lambda_=0.1, steps=10)
