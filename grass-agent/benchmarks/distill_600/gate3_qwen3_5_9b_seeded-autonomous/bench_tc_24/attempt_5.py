from grass.tools import Tools
import grass.script
with grass.script.RegionManager():
    tools = Tools()
    tools.g_region(raster="lakes")

tools.r_mask(raster="lakes", overwrite=True, quiet=True)

tools.r_mapcalc(expression="bench_lakes_mask = if(mask == 1, 1, 0)", overwrite=True)
