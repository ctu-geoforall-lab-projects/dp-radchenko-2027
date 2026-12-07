from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="boundary_region", res=200, flags="a")
    tools.r_resamp_interp(input="elevation", output="distill_region_elev_bilin_200m", method="bilinear")
    tools.r_mapcalc(expression="distill_region_elev_scaled_200m = double(distill_region_elev_bilin_200m) / 100.0")
