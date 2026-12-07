from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="lakes", flags="p")
    tools.r_lake(elevation="elevation", water_level=150, lake="lake_150", coordinates="635000,216500")
    tools.r_mapcalc(expression="bench_lakes_mask = if(lake_150 > 0, 1, 0)")
    tools.r_mask(raster="bench_lakes_mask", maskcats="1")
