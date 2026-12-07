from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="geology", res=20, flags="a")
    tools.r_resamp_interp(
        input="elevation",
        output="distill_geol_elev_bilin_20m",
        method="bilinear",
    )
    tools.r_mapcalc(
        expression="distill_geol_elev_norm01_20m = (distill_geol_elev_bilin_20m - 50.0) / 110.0"
    )
