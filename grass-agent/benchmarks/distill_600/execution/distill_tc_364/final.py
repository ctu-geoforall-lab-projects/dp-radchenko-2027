from grass.tools import Tools
import grass.script

tools = Tools()

tools.g_copy(vector="firestations,distill_firestations_with_elev")

tools.v_db_addcolumn(
    map="distill_firestations_with_elev",
    columns="site_elev double precision",
)

with grass.script.RegionManager():
    tools.g_region(raster="elevation")
    tools.v_what_rast(
        map="distill_firestations_with_elev",
        type="point",
        raster="elevation",
        column="site_elev",
    )
