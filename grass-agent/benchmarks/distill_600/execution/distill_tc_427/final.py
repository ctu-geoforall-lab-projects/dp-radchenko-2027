from grass.tools import Tools
tools = Tools()

import grass.script

tools.g_copy(vector="firestations,distill_firestations_elev_sampled")

tools.v_db_addcolumn(
    map="distill_firestations_elev_sampled",
    columns="elev_m double precision"
)

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_what_rast(
        map="distill_firestations_elev_sampled",
        raster="elevation",
        column="elev_m"
    )
