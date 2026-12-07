from grass.tools import Tools
tools = Tools()

import grass.script

tools.g_copy(vector="zipcodes,distill_zipcodes_elev_zonal", overwrite=True)

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_rast_stats(
        map="distill_zipcodes_elev_zonal",
        raster="elevation",
        column_prefix="elev",
        type="area",
        flags="c",
    )
