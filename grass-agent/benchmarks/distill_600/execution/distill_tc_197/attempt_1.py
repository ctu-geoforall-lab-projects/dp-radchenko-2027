from grass.tools import Tools
tools = Tools()

import grass.script

tools.g_copy(vector="firestations,distill_firestations_with_terrain")
tools.v_db_addcolumn(map="distill_firestations_with_terrain", columns="landuse_cat integer")

with grass.script.RegionManager():
    tools.g_region(raster="landuse")
    tools.v_what_rast(map="distill_firestations_with_terrain", raster="landuse", column="landuse_cat")
