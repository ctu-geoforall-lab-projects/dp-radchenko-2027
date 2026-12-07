from grass.tools import Tools
tools = Tools()
import io
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="landuse")
    rules = io.StringIO("1:2:10\n3:4:20\n5:6:30\n")
    tools.r_recode(input="landuse", output="distill_landuse_three_macro_tiers", rules=rules)
    tools.r_neighbors(input="distill_landuse_three_macro_tiers", output="distill_landuse_macro_mode3x3", size=3, method="mode")
