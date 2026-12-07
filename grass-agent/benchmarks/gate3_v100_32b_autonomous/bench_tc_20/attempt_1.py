from grass.tools import Tools
tools = Tools()
import grass.script
with grass.script.RegionManager():
    tools.g_region(raster="landuse")
reclass_rules = "1 thru 25: 1\n26 thru 75: 2\n76 thru 200: 3"
tools.r_recode(input="landuse", output="bench_landuse_reclass", rules="-", stdin_=reclass_rules)
