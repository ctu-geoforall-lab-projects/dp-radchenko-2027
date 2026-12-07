from grass.tools import Tools
tools = Tools()

import grass.script

tools.v_select(
    ainput="zipcodes",
    binput="firestations",
    output="distill_zipcodes_with_fire",
    operator="intersects",
)

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_rast_stats(
        map="distill_zipcodes_with_fire",
        raster="elevation",
        column_prefix="elev",
    )
