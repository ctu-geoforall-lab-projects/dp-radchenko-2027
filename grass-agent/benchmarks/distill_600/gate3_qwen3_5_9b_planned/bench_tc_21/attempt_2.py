from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.g_region(raster="lakes")
tools.r_to_vect(input="lakes", output="bench_lakes_polygons", type="area", flags="-s")
