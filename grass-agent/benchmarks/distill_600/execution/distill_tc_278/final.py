from grass.tools import Tools
import grass.script

tools = Tools()

tools.v_extract(input="zipcodes", type="centroid", output="distill_zipcodes_ctr_pts")
tools.v_db_addcolumn(map="distill_zipcodes_ctr_pts", columns="landuse_cat integer")

with grass.script.RegionManager():
    tools.g_region(raster="landuse")
    tools.v_what_rast(map="distill_zipcodes_ctr_pts", type="centroid", raster="landuse", column="landuse_cat")
