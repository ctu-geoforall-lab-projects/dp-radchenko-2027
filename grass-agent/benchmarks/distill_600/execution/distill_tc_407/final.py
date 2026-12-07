from grass.tools import Tools
tools = Tools()

import grass.script

tools.g_copy(vector="hospitals,distill_hospitals_with_relief", overwrite=True)
tools.v_db_addcolumn(map="distill_hospitals_with_relief", columns="shade_val double precision")

with grass.script.RegionManager():
    tools.g_region(raster="elevation_shade")
    tools.v_what_rast(map="distill_hospitals_with_relief", raster="elevation_shade", column="shade_val")
