from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="geology", res=25, flags="a")
    tools.r_resamp_interp(
        input="elevation",
        output="distill_geol_elev_bilin_25m",
        method="bilinear",
        overwrite=True,
    )
    tools.r_mapcalc(
        expression="distill_geol_elev_norm_25m = (distill_geol_elev_bilin_25m - 50.0) / 120.0",
        overwrite=True,
    )
