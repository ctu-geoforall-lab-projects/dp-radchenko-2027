from grass.tools import Tools
tools = Tools()

tools.g_copy(vector="schools,distill_schools_with_elev")
tools.v_db_addcolumn(map="distill_schools_with_elev", columns="elev_val double precision")
tools.v_what_rast(map="distill_schools_with_elev", raster="elevation", column="elev_val")
