from grass.tools import Tools
tools = Tools()
import grass.script

with grass.script.RegionManager():
    tools.r_mapcalc(expression="bench_elevation_below_200 = if(elevation <= 200, elevation, null())")
