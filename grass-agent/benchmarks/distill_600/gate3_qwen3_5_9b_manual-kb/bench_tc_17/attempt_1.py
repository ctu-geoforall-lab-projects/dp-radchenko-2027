from grass import tools
Tools = tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation", flags="-p")
    tools.r_smooth_edgepreserve(input="elevation", output="bench_elevation_smoothed", function="tukey", threshold=5, lambda=0.1, steps=10)
