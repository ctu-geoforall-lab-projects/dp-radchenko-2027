from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(raster="landuse")
    tools.r_mapcalc(expression="distill_dev_binary_rast = if(landuse == 1, 1, null())")
    tools.r_clump(input="distill_dev_binary_rast", output="distill_dev_patches_rast", flags="d")
    tools.r_to_vect(input="distill_dev_patches_rast", output="distill_dev_patches_vect", type="area")
