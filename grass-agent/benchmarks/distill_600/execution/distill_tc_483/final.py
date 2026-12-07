from grass.tools import Tools
tools = Tools()

import grass.script

tools.g_copy(vector="zipcodes,distill_zipcodes_elev_stats_poly")

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_rast_stats(
        map="distill_zipcodes_elev_stats_poly",
        raster="elevation",
        column_prefix="elev",
        method="minimum,maximum,average",
        type="area",
    )
