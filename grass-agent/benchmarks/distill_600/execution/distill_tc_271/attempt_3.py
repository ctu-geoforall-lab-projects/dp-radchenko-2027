from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="landuse")
    tools.r_to_vect(input="landuse", output="landuse_vect", type="area", column="landuse_value", overwrite=True)
    tools.v_rast_stats(map="landuse_vect", raster="elevation", column_prefix="med", method="median", type="area", flags="c")
    tools.v_to_rast(input="landuse_vect", output="distill_landuse_median_elev", use="attr", attribute_column="med_median", type="area", overwrite=True)
