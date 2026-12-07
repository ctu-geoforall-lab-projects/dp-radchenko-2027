from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="zipcodes", res=25)
    tools.r_resamp_interp(
        input="elevation",
        output="distill_zipcodes_elev_bilinear_25m",
        method="bilinear",
        overwrite=True,
    )
    tools.r_mapcalc(
        expression="distill_zipcodes_elev_norm_25m = (double(distill_zipcodes_elev_bilinear_25m) - 50.0) / 100.0",
        overwrite=True,
    )
