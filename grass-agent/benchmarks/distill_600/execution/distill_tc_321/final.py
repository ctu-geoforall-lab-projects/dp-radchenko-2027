from grass.tools import Tools
import grass.script

tools = Tools()

tools.g_copy(vector="hospitals,distill_hospitals_elev_sampled")
tools.v_db_addcolumn(map="distill_hospitals_elev_sampled", columns="elev_val double precision")

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_what_rast(
        map="distill_hospitals_elev_sampled",
        raster="elevation",
        column="elev_val",
    )
