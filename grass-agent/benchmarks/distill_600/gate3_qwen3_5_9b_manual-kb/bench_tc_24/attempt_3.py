from grass.tools import Tools
import grass.script
tools = Tools()
with grass.script.RegionManager():
    tools.g_region(raster="lakes")
    tools.r_mapcalc(expression="bench_lakes_mask = if(i.isnull(lakes), null(), 0)")
    tools.r_mask(raster="bench_lakes_mask", flags="-i", overwrite=True)
