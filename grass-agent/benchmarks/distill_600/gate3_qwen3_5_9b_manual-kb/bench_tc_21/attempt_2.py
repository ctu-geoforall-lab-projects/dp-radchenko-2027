from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation", flags="-p")
    tools.r_to_vect(input="lakes", output="bench_lakes_polygons", type="area")
