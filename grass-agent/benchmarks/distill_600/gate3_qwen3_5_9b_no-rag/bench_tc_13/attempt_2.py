from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.r_mapcalc(expression="bench_high_elevation = if(elevation > 150, 1, null())")
