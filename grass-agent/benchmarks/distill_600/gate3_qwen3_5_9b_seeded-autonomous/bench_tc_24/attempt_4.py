from grass.tools import Tools
tools = Tools()

import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="lakes")

tools.r_mask(raster="lakes", overwrite=None, quiet=None)

tools.r_mapcalc(expression="bench_lakes_mask = if(mask == 1, 1, null())", overwrite=None)
