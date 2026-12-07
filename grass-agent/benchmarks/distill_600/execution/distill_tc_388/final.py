from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.r_neighbors(
        input="elevation",
        output="distill_elev_local_relief_5x5",
        size=5,
        method="range",
        overwrite=True,
    )
    tools.g_copy(
        vector="zipcodes,distill_zipcodes_relief_stats",
        overwrite=True,
    )
    tools.v_rast_stats(
        map="distill_zipcodes_relief_stats",
        raster="distill_elev_local_relief_5x5",
        column_prefix="rel",
        flags="c",
    )
