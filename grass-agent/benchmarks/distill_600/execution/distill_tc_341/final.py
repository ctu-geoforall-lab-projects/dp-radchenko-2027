from grass.tools import Tools
import grass.script

tools = Tools()

tools.g_copy(vector="schools,distill_schools_elev_sampled", overwrite=True)
tools.v_db_addcolumn(map="distill_schools_elev_sampled", columns="elev_m double precision")

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_what_rast(map="distill_schools_elev_sampled", raster="elevation", column="elev_m")
