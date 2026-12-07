from grass.tools import Tools
import grass.script
tools = Tools()
r_lakes_map = "lakes"
with grass.script.RegionManager():
    tools.g_region(vector=r_lakes_map, flags="-p")
    result = tools.r_mask(raster=r_lakes_map, cats="1", output="bench_lakes_mask")
