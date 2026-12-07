from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=10)

tools.r_cost(input="elevation", output="bench_cost_surface", start_coordinates="635000,216500", memory=300)
