from grass.tools import Tools
tools = Tools()

import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="elevation", res=10)
    tools.r_slope_aspect(elevation="elevation", aspect="aspect", slope="slope")
    tools.r_flow(accumulation="accumulation", direction="direction", elevation="elevation")
    tools.r_rename(input="direction", output="bench_flow_direction")
