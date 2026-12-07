from grass.tools import Tools
import grass.script

tools = Tools()

with grass.script.RegionManager():
    tools.g_region(raster="landuse")
    tools.r_mapcalc(expression="distill_landuse_urban_cat5 = if(landuse == 5, 1, null())")
    tools.r_to_vect(input="distill_landuse_urban_cat5", output="distill_landuse_urban_polys", type="area")
