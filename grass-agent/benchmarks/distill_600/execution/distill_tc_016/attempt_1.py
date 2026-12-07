from grass.tools import Tools
tools = Tools()

import grass.script

with grass.script.RegionManager():
    tools.g_region(vector="zipcodes", res=25, flags="a")
    tools.r_resamp_stats(
        input="elevation",
        output="distill_zipcodes_elev_25m",
        method="average",
    )
