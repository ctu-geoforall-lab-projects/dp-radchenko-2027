from grass.tools import Tools

import grass.script

tools = Tools()

tools.g_copy(vector="schools,distill_schools_with_elev_landuse")

tools.v_db_addcolumn(
    map="distill_schools_with_elev_landuse",
    columns="elev_val double precision,lu_cat integer",
)

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_what_rast(
        map="distill_schools_with_elev_landuse",
        raster="elevation",
        column="elev_val",
    )

with grass.script.RegionManager():
    tools.g_region(raster="landuse")
    tools.v_what_rast(
        map="distill_schools_with_elev_landuse",
        raster="landuse",
        column="lu_cat",
    )
