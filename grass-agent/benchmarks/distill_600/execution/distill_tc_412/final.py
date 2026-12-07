from grass.tools import Tools
tools = Tools()

import io
import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="landuse")
    rules = io.StringIO("1 2 = 10\n3 4 5 = 20\n6 = 30\n* = NULL\n")
    tools.r_reclass(
        input="landuse",
        output="distill_landuse_three_tiers_reclass",
        rules=rules,
        title="Temporary reclass of landuse into three tiers",
        overwrite=True,
    )
    tools.r_mapcalc(
        expression="distill_landuse_three_tiers = distill_landuse_three_tiers_reclass",
        overwrite=True,
    )
