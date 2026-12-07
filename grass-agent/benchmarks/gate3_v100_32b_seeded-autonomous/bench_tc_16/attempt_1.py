from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation", flags="p")
    tools.r_cost(input="elevation", output="bench_cost_surface", start_coordinates="635000,216500", max_cost=0, memory=300)
