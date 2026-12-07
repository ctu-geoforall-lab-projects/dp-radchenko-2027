from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="landuse")
    tools.r_mapcalc(expression="distill_lu_water_bin = if(landuse == 6, 1, null())", overwrite=True)
    tools.r_mapcalc(expression="distill_lu_dev_bin = if(landuse == 1, 1, null())", overwrite=True)
    tools.r_patch(input=["distill_lu_water_bin", "distill_lu_dev_bin"], output="distill_lu_water_dev_patched", overwrite=True)
